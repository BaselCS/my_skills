# Flutter Dio HTTP Client & Interceptors

Production-grade networking configuration using `dio` and `talker_dio_logger` with connection timeouts, automatic 401 token refresh queue, retry policies, and structured failure mappings.

## Required Dependencies
```yaml
dependencies:
  dio: ^5.4.3
  talker_dio_logger: ^4.2.0
```

## Architecture Pattern

### 1. Dio Singleton Provider Setup
```dart
import 'package:dio/dio.dart';
import 'package:talker_dio_logger/talker_dio_logger.dart';

class ApiClient {
  static final ApiClient _instance = ApiClient._internal();
  factory ApiClient() => _instance;

  late final Dio dio;

  ApiClient._internal() {
    dio = Dio(
      BaseOptions(
        baseUrl: 'https://api.example.com/v1',
        connectTimeout: const Duration(seconds: 15),
        receiveTimeout: const Duration(seconds: 15),
        headers: {
          'Content-Type': 'application/json',
          'Accept': 'application/json',
        },
      ),
    );

    dio.interceptors.addAll([
      AuthInterceptor(dio: dio),
      RetryInterceptor(dio: dio),
      TalkerDioLogger(
        settings: const TalkerDioLoggerSettings(
          printRequestHeaders: true,
          printResponseHeaders: false,
          printResponseMessage: true,
        ),
      ),
    ]);
  }
}
```

### 2. Auth Interceptor with Token Refresh Queue
```dart
import 'package:dio/dio.dart';
import 'dart:async';

class AuthInterceptor extends QueuedInterceptor {
  final Dio dio;
  bool _isRefreshing = false;
  final List<Completer<void>> _pendingRequests = [];

  AuthInterceptor({required this.dio});

  @override
  void onRequest(RequestOptions options, RequestInterceptorHandler handler) async {
    final token = await _getAccessToken();
    if (token != null) {
      options.headers['Authorization'] = 'Bearer $token';
    }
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
          
          for (var completer in _pendingRequests) {
            completer.complete();
          }
          _pendingRequests.clear();

          // Retry initial failed request
          final retryOptions = err.requestOptions;
          retryOptions.headers['Authorization'] = 'Bearer $newToken';
          final response = await dio.fetch(retryOptions);
          return handler.resolve(response);
        } catch (refreshErr) {
          _isRefreshing = false;
          for (var completer in _pendingRequests) {
            completer.completeError(refreshErr);
          }
          _pendingRequests.clear();
          return handler.reject(err);
        }
      } else {
        // Queue subsequent 401s while refresh in flight
        final completer = Completer<void>();
        _pendingRequests.add(completer);
        await completer.future;

        final token = await _getAccessToken();
        final retryOptions = err.requestOptions;
        retryOptions.headers['Authorization'] = 'Bearer $token';
        final response = await dio.fetch(retryOptions);
        return handler.resolve(response);
      }
    }
    handler.next(err);
  }

  Future<String?> _getAccessToken() async => 'ACCESS_TOKEN';
  Future<String> _refreshToken() async => 'NEW_ACCESS_TOKEN';
}
```

### 3. Dart 3 Sealed Result & Failure Mapping
```dart
sealed class Result<T, E> {
  const Result();
}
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
final class NetworkFailure extends Failure {
  const NetworkFailure(super.message);
}
final class AuthFailure extends Failure {
  const AuthFailure(super.message);
}
final class TimeoutFailure extends Failure {
  const TimeoutFailure(super.message);
}

Failure mapDioException(DioException e) {
  return switch (e.type) {
    DioExceptionType.connectionTimeout ||
    DioExceptionType.receiveTimeout ||
    DioExceptionType.sendTimeout =>
      TimeoutFailure(e.message ?? 'Connection timed out'),
    DioExceptionType.badResponse =>
      e.response?.statusCode == 401
          ? AuthFailure('Unauthorized access')
          : ServerFailure(e.message ?? 'Server error', statusCode: e.response?.statusCode),
    DioExceptionType.connectionError =>
      NetworkFailure('No network connection'),
    _ => ServerFailure(e.message ?? 'Unknown request error')
  };
}
```