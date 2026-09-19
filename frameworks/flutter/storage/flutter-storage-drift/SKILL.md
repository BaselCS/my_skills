---
id: flutter-storage-drift
name: 'Flutter Embedded Local Storage: Drift (SQLite)'
framework: flutter
version: 1.0.0
triggers:
  dependency_contains:
  - drift
  - sqlite3_flutter_libs
  file_patterns:
  - '*drift*.dart'
  - '*app_database*.dart'
conflicts_with:
- flutter-storage-objectbox
tokens_budget: 421
---

# Flutter Embedded Local Storage: Drift (SQLite)

## Architecture Overview
Drift is a type-safe, reactive persistence library for SQLite in Dart and Flutter.

## Database Schema & Queries
```dart
import 'package:drift/drift.dart';
import 'package:drift/native.dart';

part 'app_database.g.dart';

class Users extends Table {
  IntColumn get id => integer().autoIncrement()();
  TextColumn get email => text().unique()();
  TextColumn get name => text().withLength(min: 1, max: 100)();
  DateTimeColumn get createdAt => dateTime().withDefault(currentDateAndTime)();
}

@DriftDatabase(tables: [Users])
class AppDatabase extends _$AppDatabase {
  AppDatabase(QueryExecutor e) : super(e);

  @override
  int get schemaVersion => 1;

  // Reactive watch query
  Stream<List<User>> watchAllUsers() => select(users).watch();

  // Transactional insert with conflict resolution
  Future<int> insertOrUpdateUser(UsersCompanion user) {
    return into(users).insertOnConflictUpdate(user);
  }
}
```

## Offline-First Sync Pattern
1. UI subscribes to `db.watchAllUsers()`.
2. Write actions write directly to local Drift DB first and append a sync queue record.
3. Background sync worker consumes queue, transmits to backend API, and marks items synchronized.
