---
id: "flutter-use-dio"
name: "Flutter Dio HTTP Client & Interceptors"
framework: "flutter"
version: "1.0.0"
triggers:
  dependency_contains: ["dio"]
  file_patterns: ["*dio*.dart", "*api_client*.dart"]
conflicts_with: ["flutter-use-http-package"]
tokens_budget: 1200
---

# Flutter Dio HTTP Client & Interceptors

Production networking configuration with connection timeouts, automatic 401 token refresh queue, retry policies, and structured failure mappings.

## Dependencies
```yaml
dependencies:
  dio: ^5.4.3
  talker_dio_logger: ^4.2.0
```

## Architecture Pattern

### 1. Dio Singleton Setup
```dart
import 'package:dio/dio.dart';
import 'package:talker_dio_logger/talker_dio_logger.dart';

class ApiClient {
  static final ApiClient _instance = ApiClient._internal();
  factory ApiClient() => _instance;
  late final Dio dio;

  ApiClient._internal() {
    dio = Dio(BaseOptions(
      baseUrl: 'https://api.example.com/v1',
      connectTimeout: const Duration(seconds: 15),
      receiveTimeout: const Duration(seconds: 15),
      headers: {'Content-Type': 'application/json', 'Accept': 'application/json'},
    ));

    dio.interceptors.addAll([
      AuthInterceptor(dio: dio, onSessionExpired: () {}),
      TalkerDioLogger(settings: const TalkerDioLoggerSettings(printResponseMessage: true)),
    ]);
  }
}
```

### 2. Auth Interceptor with 401 Queue
```dart
import 'dart:async';
import 'package:dio/dio.dart';

class AuthInterceptor extends QueuedInterceptor {
  final Dio dio;
  final void Function() onSessionExpired;
  bool _isRefreshing = false;
  final List<Completer<void>> _pending = [];

  AuthInterceptor({required this.dio, required this.onSessionExpired});

  @override
  void onRequest(RequestOptions options, RequestInterceptorHandler handler) async {
    final token = await _getToken();
    if (token != null) options.headers['Authorization'] = 'Bearer $token';
    handler.next(options);
  }

  @override
  void onError(DioException err, ErrorInterceptorHandler handler) async {
    if (err.response?.statusCode == 401) {
      if (!_isRefreshing) {
        _isRefreshing = true;
        try {
          final newToken = await _refreshToken();
          _isRefreshing = false;
          for (var c in _pending) { c.complete(); }
          _pending.clear();

          final opts = err.requestOptions;
          opts.headers['Authorization'] = 'Bearer $newToken';
          return handler.resolve(await dio.fetch(opts));
        } catch (e) {
          _isRefreshing = false;
          for (var c in _pending) { c.completeError(e); }
          _pending.clear();
          onSessionExpired();
          return handler.reject(err);
        }
      } else {
        final completer = Completer<void>();
        _pending.add(completer);
        try {
          await completer.future;
          final token = await _getToken();
          final opts = err.requestOptions;
          opts.headers['Authorization'] = 'Bearer $token';
          return handler.resolve(await dio.fetch(opts));
        } catch (e) {
          return handler.reject(err);
        }
      }
    }
    handler.next(err);
  }

  Future<String?> _getToken() async => 'ACCESS_TOKEN';
  Future<String> _refreshToken() async => 'NEW_ACCESS_TOKEN';
}
```

### 3. Dart 3 Sealed Result & Failure Mapping
```dart
sealed class Result<T, E> { const Result(); }
final class Success<T, E> extends Result<T, E> {
  final T data;
  const Success(this.data);
}
final class FailureResult<T, E> extends Result<T, E> {
  final E failure;
  const FailureResult(this.failure);
}

sealed class Failure {
  final String message;
  const Failure(this.message);
}
final class ServerFailure extends Failure {
  final int? statusCode;
  const ServerFailure(super.message, {this.statusCode});
}
final class NetworkFailure extends Failure { const NetworkFailure(super.message); }
final class AuthFailure extends Failure { const AuthFailure(super.message); }
final class TimeoutFailure extends Failure { const TimeoutFailure(super.message); }

Failure mapDioException(DioException e) {
  return switch (e.type) {
    DioExceptionType.connectionTimeout ||
    DioExceptionType.receiveTimeout ||
    DioExceptionType.sendTimeout =>
      TimeoutFailure(e.message ?? 'Timeout'),
    DioExceptionType.badResponse =>
      e.response?.statusCode == 401
          ? const AuthFailure('Unauthorized')
          : ServerFailure(e.message ?? 'Server error', statusCode: e.response?.statusCode),
    DioExceptionType.connectionError =>
      const NetworkFailure('No network connection'),
    _ => ServerFailure(e.message ?? 'Request error')
  };
}
```
