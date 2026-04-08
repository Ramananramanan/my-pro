from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import ContactForm
from .serializers import ContactFormSerializer

class ContactFormView(APIView):
    def post(self, request):
        serializer = ContactFormSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {'success': 'Form submitted successfully', 'data': serializer.data},
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
def get(self, request):
        forms = ContactForm.objects.all()
        serializer = ContactFormSerializer(forms, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class ContactFormDetailView(APIView):
    def get(self, request, pk):
        try:
            form = ContactForm.objects.get(pk=pk)
            serializer = ContactFormSerializer(form)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ContactForm.DoesNotExist:
            return Response({'error': 'Form not found'}, status=status.HTTP_404_NOT_FOUND)