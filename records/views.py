from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from .models import StudentRecord
from .serializers import StudentRecordSerializer
from .permissions import IsAdminOrFaculty


class StudentRecordViewSet(ModelViewSet):
    queryset = StudentRecord.objects.all()   # 👈 ADD THIS LINE
    serializer_class = StudentRecordSerializer

    def get_queryset(self):
        user = self.request.user

        if user.groups.filter(name="Admin").exists():
            return StudentRecord.objects.all()

        if user.groups.filter(name="Faculty").exists():
            return StudentRecord.objects.all()

        return StudentRecord.objects.filter(owner=user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def get_permissions(self):
        if self.action in ['create', 'destroy']:
            permission_classes = [IsAdminUser]
        elif self.action in ['update', 'partial_update']:
            permission_classes = [IsAdminOrFaculty]
        else:
            permission_classes = [IsAuthenticated]

        return [permission() for permission in permission_classes]