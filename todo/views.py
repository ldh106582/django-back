from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json
from .models import Task


@csrf_exempt
@require_http_methods(["GET", "POST"])
def task_list(request):
    """
    GET: 모든 할일 목록 조회
    POST: 새로운 할일 생성
    """
    if request.method == 'GET':
        tasks = Task.objects.all()
        data = [{
            'id': task.id,
            'title': task.title,
            'description': task.description,
            'completed': task.completed,
            'created_at': task.created_at.isoformat(),
            'updated_at': task.updated_at.isoformat(),
        } for task in tasks]
        return JsonResponse({'tasks': data}, safe=False)
    
    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            task = Task.objects.create(
                title=data.get('title', ''),
                description=data.get('description', ''),
                completed=data.get('completed', False)
            )
            return JsonResponse({
                'id': task.id,
                'title': task.title,
                'description': task.description,
                'completed': task.completed,
                'created_at': task.created_at.isoformat(),
                'updated_at': task.updated_at.isoformat(),
            }, status=201)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)


@csrf_exempt
@require_http_methods(["GET", "PUT", "DELETE"])
def task_detail(request, pk):
    """
    GET: 특정 할일 조회
    PUT: 특정 할일 수정
    DELETE: 특정 할일 삭제
    """
    try:
        task = Task.objects.get(pk=pk)
    except Task.DoesNotExist:
        return JsonResponse({'error': 'Task not found'}, status=404)
    
    if request.method == 'GET':
        return JsonResponse({
            'id': task.id,
            'title': task.title,
            'description': task.description,
            'completed': task.completed,
            'created_at': task.created_at.isoformat(),
            'updated_at': task.updated_at.isoformat(),
        })
    
    elif request.method == 'PUT':
        try:
            data = json.loads(request.body)
            task.title = data.get('title', task.title)
            task.description = data.get('description', task.description)
            task.completed = data.get('completed', task.completed)
            task.save()
            return JsonResponse({
                'id': task.id,
                'title': task.title,
                'description': task.description,
                'completed': task.completed,
                'created_at': task.created_at.isoformat(),
                'updated_at': task.updated_at.isoformat(),
            })
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    
    elif request.method == 'DELETE':
        task.delete()
        return JsonResponse({'message': 'Task deleted successfully'}, status=204)
