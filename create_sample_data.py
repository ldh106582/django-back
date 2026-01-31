"""
샘플 TODO 데이터 생성 스크립트
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from todo.models import Task

# 기존 데이터 삭제
Task.objects.all().delete()

# 샘플 데이터 생성
sample_tasks = [
    {
        'title': 'Django 프로젝트 생성하기',
        'description': 'TODO 앱을 위한 Django 프로젝트 설정',
        'completed': True
    },
    {
        'title': '오라클 클라우드 계정 만들기',
        'description': '무료 티어로 계정 생성 및 인스턴스 설정',
        'completed': False
    },
    {
        'title': 'API 테스트하기',
        'description': 'Postman이나 curl로 API 엔드포인트 테스트',
        'completed': False
    },
    {
        'title': '프론트엔드 연결하기',
        'description': 'React Native 앱과 Django API 연결',
        'completed': False
    },
    {
        'title': '배포 준비하기',
        'description': 'requirements.txt, gunicorn 설정 등',
        'completed': False
    },
]

for task_data in sample_tasks:
    task = Task.objects.create(**task_data)
    status = '✓' if task.completed else '○'
    print(f'{status} {task.title}')

print(f'\n총 {Task.objects.count()}개의 샘플 작업이 생성되었습니다!')
