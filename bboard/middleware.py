from django.db.models import Count

from bboard.models import Rubric


def  my_middleware(next):
    print('Иницилизация')
    # Иницилизация
    def core_middleware(request):
        # Обработка клиентского запроса
        print('Обработка клиентского запроса')
        response = next(request)
        # Обработка ответа
        print('Обработка ответа')
        return response
    return core_middleware

class MyMiddleware:
    def __init__(self, next):
        self.next = next
        # Инициализация

    def __call__(self, request):
        # Обработка клиентского запроса
        print('Обработка запроса')
        resource = self.next(request)
        # Обработка запроса
        print('Обработка ответа')
        return resource

class RubricMiddleware:
    def __init__(self, get_responce):
        self.get_responce = get_responce

    def __call__(self, request):
        return self.get_responce(request)

    def process_template_responce(self, request, responce):
        responce.context_data['rubrics'] = Rubric.objects.annotate(
                                                cnt=Count('bb')).filter(cnt__gt=0)
        return responce

def rubrics(request):
    return {'rubrics': Rubric.objects.annotate(cnt=Count('bb')).filter(cnt__gt=0)}
