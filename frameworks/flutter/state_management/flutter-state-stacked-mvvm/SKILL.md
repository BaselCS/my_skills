---
id: "flutter-state-stacked-mvvm"
name: "Flutter State Management with Stacked MVVM Architecture"
framework: "flutter"
version: "1.0.0"
triggers:
  dependency_contains: ["stacked", "stacked_services"]
  file_patterns: ["*viewmodel*.dart", "*view_model*.dart"]
conflicts_with: ["flutter-state-bloc"]
tokens_budget: 1200
---

# Flutter State Management with Stacked MVVM Architecture

Production-grade architectural separation using Model-View-ViewModel (MVVM) in Flutter with Stacked, dependency injection, and service locators.

## Required Dependencies
```yaml
dependencies:
  flutter:
    sdk: flutter
  stacked: ^3.4.0
  stacked_services: ^1.5.0

dev_dependencies:
  build_runner: ^2.4.8
  stacked_generator: ^1.4.0
```

## Stacked App Setup & Dependency Injection

### 1. App Configuration (`app/app.dart`)
```dart
import 'package:stacked/stacked_annotations.dart';
import 'package:stacked_services/stacked_services.dart';
import '../services/api_service.dart';
import '../ui/views/home/home_view.dart';
import '../ui/views/counter/counter_view.dart';

@StackedApp(
  routes: [
    MaterialRoute(page: HomeView, initial: true),
    MaterialRoute(page: CounterView),
  ],
  dependencies: [
    LazySingleton(classType: NavigationService),
    LazySingleton(classType: DialogService),
    LazySingleton(classType: SnackbarService),
    LazySingleton(classType: ApiService),
  ],
)
class App {}
```

### 2. Main Bootstrap (`main.dart`)
```dart
import 'package:flutter/material.dart';
import 'package:stacked_services/stacked_services.dart';
import 'app/app.locator.dart';
import 'app/app.router.dart';

void main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await setupLocator();
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Stacked MVVM App',
      navigatorKey: StackedService.navigatorKey,
      onGenerateRoute: StackedRouter().onGenerateRoute,
    );
  }
}
```

## ViewModel & Reactive View Implementation

### 3. ViewModel (`counter_viewmodel.dart`)
```dart
import 'package:stacked/stacked.dart';
import 'package:stacked_services/stacked_services.dart';
import '../../app/app.locator.dart';
import '../../services/api_service.dart';

class CounterViewModel extends BaseViewModel {
  final _navigationService = locator<NavigationService>();
  final _snackbarService = locator<SnackbarService>();
  final _apiService = locator<ApiService>();

  int _counter = 0;
  int get counter => _counter;

  void onViewModelReady() async {
    setBusy(true);
    _counter = await _apiService.fetchInitialCount();
    setBusy(false);
  }

  void incrementCounter() {
    _counter++;
    rebuildUi();
    if (_counter % 5 == 0) {
      _snackbarService.showSnackbar(message: 'Reached multiple of 5!');
    }
  }

  void navigateBack() {
    _navigationService.back();
  }
}
```

### 4. View (`counter_view.dart`)
```dart
import 'package:flutter/material.dart';
import 'package:stacked/stacked.dart';
import 'counter_viewmodel.dart';

class CounterView extends StatelessWidget {
  const CounterView({super.key});

  @override
  Widget build(BuildContext context) {
    return ViewModelBuilder<CounterViewModel>.reactive(
      viewModelBuilder: () => CounterViewModel(),
      onViewModelReady: (model) => model.onViewModelReady(),
      builder: (context, model, child) => Scaffold(
        appBar: AppBar(title: const Text('Stacked Counter MVVM')),
        body: Center(
          child: model.isBusy
              ? const CircularProgressIndicator()
              : Text('Counter: ${model.counter}', style: Theme.of(context).textTheme.headlineMedium),
        ),
        floatingActionButton: FloatingActionButton(
          onPressed: model.incrementCounter,
          child: const Icon(Icons.add),
        ),
      ),
    );
  }
}
```

## Strict Architectural Rules
- ❌ **NEVER** import `package:flutter/material.dart` or `BuildContext` inside ViewModels.
- ❌ **NEVER** call `setState()` inside Views; all mutations must trigger `rebuildUi()`.
- ❌ **NEVER** perform direct HTTP / SQLite calls in ViewModels; always delegate to injected Services.
