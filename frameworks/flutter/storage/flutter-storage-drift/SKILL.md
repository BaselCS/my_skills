---
id: "flutter-storage-drift"
name: "Flutter Type-Safe SQLite Persistence with Drift"
framework: "flutter"
version: "1.0.0"
triggers:
  dependency_contains: ["drift", "sqlite3_flutter_libs"]
  file_patterns: ["*drift*.dart", "*app_database*.dart"]
conflicts_with: ["flutter-storage-objectbox"]
tokens_budget: 1200
---

# Flutter Type-Safe SQLite Persistence with Drift

Production reactive SQLite implementation in Flutter using Drift with isolate-level background execution, schema migrations, and transactional streams.

## Required Dependencies
```yaml
dependencies:
  drift: ^2.16.0
  sqlite3_flutter_libs: ^0.5.20
  path_provider: ^2.1.2
  path: ^1.9.0

dev_dependencies:
  drift_dev: ^2.16.0
  build_runner: ^2.4.8
```

## Database Schema & Background Connection

```dart
import 'dart:io';
import 'package:drift/drift.dart';
import 'package:drift/native.dart';
import 'package:path_provider/path_provider.dart';
import 'package:path/path.dart' as p;

part 'app_database.g.dart';

// Tables
class Users extends Table {
  IntColumn get id => integer().autoIncrement()();
  TextColumn get email => text().unique()();
  TextColumn get name => text().withLength(min: 1, max: 100)();
  TextColumn get avatarUrl => text().nullable()(); // Added in schema v2
  DateTimeColumn get createdAt => dateTime().withDefault(currentDateAndTime)();
}

class SyncQueue extends Table {
  IntColumn get id => integer().autoIncrement()();
  TextColumn get endpoint => text()();
  TextColumn get payloadJson => text()();
  BoolColumn get isProcessed => boolean().withDefault(const Constant(false))();
}

@DriftDatabase(tables: [Users, SyncQueue])
class AppDatabase extends _$AppDatabase {
  AppDatabase() : super(_openConnection());

  @override
  int get schemaVersion => 2;

  @override
  MigrationStrategy get migration => MigrationStrategy(
    onCreate: (Migrator m) async {
      await m.createAll();
    },
    onUpgrade: (Migrator m, int from, int to) async {
      if (from < 2) {
        // Migration to v2: Add avatarUrl column
        await m.addColumn(users, users.avatarUrl);
      }
    },
    beforeOpen: (details) async {
      // Enable SQLite foreign key constraints
      await customStatement('PRAGMA foreign_keys = ON');
    },
  );

  // Reactive Watch Query
  Stream<List<User>> watchAllUsers() {
    return (select(users)..orderBy([(u) => OrderingTerm.desc(u.createdAt)])).watch();
  }

  // Batch Insert / Transaction
  Future<void> insertUsersBatch(List<UsersCompanion> entries) async {
    await batch((batch) {
      batch.insertAllOnConflictUpdate(users, entries);
    });
  }
}

// Background Isolate Database Connection
LazyDatabase _openConnection() {
  return LazyDatabase(() async {
    final dbFolder = await getApplicationDocumentsDirectory();
    final file = File(p.join(dbFolder.path, 'app_database.sqlite'));

    // Runs SQLite operations in a separate background isolate
    return NativeDatabase.createInBackground(file);
  });
}
```

## Offline-First Repository Pattern
```dart
class UserRepository {
  final AppDatabase _db;
  UserRepository(this._db);

  Stream<List<User>> get usersStream => _db.watchAllUsers();

  Future<void> saveUserLocally(String email, String name) async {
    await _db.into(_db.users).insertOnConflictUpdate(
      UsersCompanion.insert(
        email: email,
        name: name,
      ),
    );
  }
}
```
