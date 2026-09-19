---
id: flutter-state-bloc
name: 'Flutter State Management: BLoC'
framework: flutter
version: 1.0.0
triggers:
  dependency_contains:
  - flutter_bloc
  - bloc
  file_patterns:
  - '*bloc*.dart'
  - '*event*.dart'
  - '*state*.dart'
conflicts_with:
- flutter-state-stacked-mvvm
tokens_budget: 706
---

# Flutter State Management: BLoC

## Architecture Overview
BLoC (Business Logic Component) enforces strict unidirectional data flow via reactive Events and States using Dart 3 sealed class hierarchies.

- **Event**: Unidirectional input dispatched from UI to Bloc (`bloc.add(Event())`).
- **State**: Immutable snapshot emitted by Bloc and observed by UI.
- **BlocBuilder**: Pure widget rebuilds based on state changes.
- **BlocListener**: Side-effects only (navigation, snackbars, dialogs) executed once per state change.

## Implementation Pattern

### 1. Events & States
```dart
sealed class AuthEvent {}
final class AuthLoginRequested extends AuthEvent {
  final String email;
  final String password;
  AuthLoginRequested({required this.email, required this.password});
}
final class AuthLogoutRequested extends AuthEvent {}

sealed class AuthState {}
final class AuthInitial extends AuthState {}
final class AuthLoading extends AuthState {}
final class AuthAuthenticated extends AuthState {
  final String userId;
  AuthAuthenticated(this.userId);
}
final class AuthFailure extends AuthState {
  final String errorMessage;
  AuthFailure(this.errorMessage);
}
```

### 2. Bloc Logic with Concurrency Transformers
```dart
import 'package:flutter_bloc/flutter_bloc.dart';
import 'package:bloc_concurrency/bloc_concurrency.dart';

class AuthBloc extends Bloc<AuthEvent, AuthState> {
  final AuthService _authService;

  AuthBloc(this._authService) : super(AuthInitial()) {
    on<AuthLoginRequested>(
      _onLoginRequested,
      transformer: droppable(), // Ignore new login clicks while processing
    );
    on<AuthLogoutRequested>(
      _onLogoutRequested,
      transformer: restartable(),
    );
  }

  Future<void> _onLoginRequested(AuthLoginRequested event, Emitter<AuthState> emit) async {
    emit(AuthLoading());
    try {
      final user = await _authService.login(event.email, event.password);
      emit(AuthAuthenticated(user.id));
    } catch (e) {
      emit(AuthFailure(e.toString()));
    }
  }

  Future<void> _onLogoutRequested(AuthLogoutRequested event, Emitter<AuthState> emit) async {
    await _authService.logout();
    emit(AuthInitial());
  }
}
```

## Anti-Patterns
- ❌ **NEVER** navigate or show dialogs inside `BlocBuilder`. Always use `BlocListener` or `BlocConsumer`.
- ❌ **NEVER** mutate states in-place; always emit new immutable state instances.
