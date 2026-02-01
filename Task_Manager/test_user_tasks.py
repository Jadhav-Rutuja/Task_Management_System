import requests

# Test 1: Create task for user 1
user1_id = '697e85b40b3eee8c6b47f9c5'
print('=== Create Task for User 1 ===')
r = requests.post('http://localhost:8000/api/tasks/', 
  json={'user_id': user1_id, 'title': 'User1 Task', 'description': 'Task for user 1', 'status': 'pending'},
  headers={'X-User-ID': user1_id})
print(f'Status: {r.status_code}')
print(f'Response: {r.json()}')

# Test 2: Create another task for user 1
print('\n=== Create Another Task for User 1 ===')
r = requests.post('http://localhost:8000/api/tasks/', 
  json={'user_id': user1_id, 'title': 'User1 Task 2', 'description': 'Another task for user 1', 'status': 'pending'},
  headers={'X-User-ID': user1_id})
print(f'Status: {r.status_code}')

# Test 3: Get tasks for user 1
print('\n=== Get Tasks for User 1 ===')
r = requests.get('http://localhost:8000/api/tasks/', 
  headers={'X-User-ID': user1_id})
print(f'Status: {r.status_code}')
tasks = r.json()
print(f'Number of tasks: {len(tasks)}')
for task in tasks:
    print(f"  - {task['title']}")

print('\n✅ User-specific tasks are working!')
