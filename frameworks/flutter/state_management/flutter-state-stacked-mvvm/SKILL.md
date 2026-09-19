---
id: flutter-state-stacked-mvvm
name: 'Flutter State Management: Stacked (MVVM)'
framework: flutter
version: 1.0.0
triggers:
  dependency_contains:
  - stacked
  - stacked_services
  file_patterns:
  - '*viewmodel*.dart'
  - '*view_model*.dart'
conflicts_with:
- flutter-state-bloc
tokens_budget: 719
---

# Flutter State Management: Stacked (MVVM)

## Architecture Overview
Stacked provides clean separation of concerns using the Model-View-ViewModel (MVVM) pattern in Flutter.

- **View**: Pure declarative UI. Renders widgets and delegates user interactions directly to the ViewModel.
- **ViewModel**: Manages UI state and business logic. NEVER imports `package:flutter/material.dart` or holds `BuildContext`.
- **Services**: Long-lived singletons handling API, database, navigation, or platform features registered in `StackedLocator`.

## Implementation Pattern

### 1. View Definition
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
      onViewModelReady: (viewModel) => viewModel.initialise(),
      builder: (context, viewModel, child) => Scaffold(
        appBar: AppBar(title: const Text('Counter MVVM')),
        body: Center(
          child: viewModel.isBusy
              ? const CircularProgressIndicator()
              : Text('Count: ${viewModel.count}', style: Theme.of(context).textTheme.headlineMedium),
        ),
        floatingActionButton: FloatingActionButton(
          onPressed: viewModel.incrementCounter,
          child: const Icon(Icons.add),
        ),
      ),
    );
  }
}
```

### 2. ViewModel Definition
```dart
import 'package:stacked/stacked.dart';
import 'package:stacked_services/stacked_services.dart';
import '../app/app.locator.dart';
import '../services/analytics_service.dart';

class CounterViewModel extends BaseViewModel {
  final _navigationService = locator<NavigationService>();
  final _analyticsService = locator<AnalyticsService>();

  int _count = 0;
  int get count => _count;

  void initialise() {
    setBusy(true);
    _count = 10;
    setBusy(false);
  }

  void incrementCounter() {
    _count++;
    rebuildUi();
    _analyticsService.logEvent('counter_incremented', {'new_count': _count});
  }
}
```

## Anti-Patterns & Strict Rules
- ❌ **NEVER** import `BuildContext` into ViewModel.
- ❌ **NEVER** invoke `setState` inside View; all state must reside in ViewModel.
- ❌ **NEVER** perform HTTP or direct database calls inside ViewModel; delegate to injected Services.
