---
id: flutter-storage-objectbox
name: 'Flutter Embedded Local Storage: ObjectBox'
framework: flutter
version: 1.0.0
triggers:
  dependency_contains:
  - objectbox
  - objectbox_flutter_libs
  file_patterns:
  - '*objectbox*.dart'
conflicts_with:
- flutter-storage-drift
tokens_budget: 369
---

# Flutter Embedded Local Storage: ObjectBox

## Architecture Overview
ObjectBox is an ultra-fast NoSQL/ACID object database engineered specifically for mobile and edge devices with O(1) index lookups.

## Implementation Pattern
```dart
import 'package:objectbox/objectbox.dart';

@Entity()
class TaskEntity {
  @Id()
  int id = 0;

  @Index()
  String title;

  bool isCompleted;
  DateTime timestamp;

  TaskEntity({
    this.id = 0,
    required this.title,
    this.isCompleted = false,
    required this.timestamp,
  });
}

class TaskRepository {
  final Box<TaskEntity> _taskBox;

  TaskRepository(Store store) : _taskBox = store.box<TaskEntity>();

  Stream<List<TaskEntity>> watchPendingTasks() {
    return _taskBox
        .query(TaskEntity_.isCompleted.equals(false))
        .order(TaskEntity_.timestamp, flags: Order.descending)
        .watch(triggerImmediately: true)
        .map((query) => query.find());
  }

  void putTask(TaskEntity task) => _taskBox.put(task);
  void deleteTask(int id) => _taskBox.remove(id);
}
```
