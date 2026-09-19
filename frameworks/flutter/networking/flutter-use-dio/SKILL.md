---
id: flutter-use-dio
name: Flutter Dio HTTP Client & Interceptors
framework: flutter
version: 1.0.0
triggers:
  dependency_contains:
  - dio
  file_patterns:
  - '*dio*.dart'
  - '*api_client*.dart'
conflicts_with:
- flutter-use-http-package
tokens_budget: 696
---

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

## Extended Reference
Detailed architecture and extended examples are available in [references/detailed-guide.md](references/detailed-guide.md).
