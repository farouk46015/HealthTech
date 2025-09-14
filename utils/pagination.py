from rest_framework import pagination, response


class StandardSetPagination(pagination.PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100

    def paginate_queryset(self, queryset, request, view=None):
        if request.query_params.get('page', None) == 'all':
            return None
        else:
            return super().paginate_queryset(queryset, request, view)

    def get_paginated_response(self, data):
        return response.Response({
            'page': self.page.number,
            'page_size': len(data),
            'count': self.page.paginator.count,
            'next': self.get_next_link(),
            'previous': self.get_previous_link(),
            'data': data
        })


class LargeSetPagination(pagination.PageNumberPagination):
    page_size = 20
    page_size_query_param = 'page_size'
    max_page_size = 200

    def paginate_queryset(self, queryset, request, view=None):
        if request.query_params.get('page', None) == 'all':
            return None
        else:
            return super().paginate_queryset(queryset, request, view)

    def get_paginated_response(self, data):
        return response.Response({
            'page': self.page.number,
            'page_size': self.page_size,
            'count': self.page.paginator.count,
            'next': self.get_next_link(),
            'previous': self.get_previous_link(),
            'data': data
        })
