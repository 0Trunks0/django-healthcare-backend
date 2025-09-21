from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import PatientDoctorMapping
from .serializers import PatientDoctorMappingSerializer, PatientDoctorMappingCreateSerializer
from patients.models import Patient

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_mapping(request):
    try:
        serializer = PatientDoctorMappingCreateSerializer(data=request.data)
        if serializer.is_valid():
            # Verify patient belongs to current user
            patient = serializer.validated_data['patient']
            if patient.created_by != request.user:
                return Response({'error': 'You can only assign doctors to your own patients'}, 
                              status=status.HTTP_403_FORBIDDEN)
            
            mapping = serializer.save()
            return Response(
                PatientDoctorMappingSerializer(mapping).data,
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_mappings(request):
    try:
        # Only show mappings for patients created by the current user
        mappings = PatientDoctorMapping.objects.filter(patient__created_by=request.user, is_active=True)
        serializer = PatientDoctorMappingSerializer(mappings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_patient_doctors(request, patient_id):
    try:
        # Verify patient belongs to current user
        patient = Patient.objects.get(pk=patient_id, created_by=request.user)
        mappings = PatientDoctorMapping.objects.filter(patient=patient, is_active=True)
        serializer = PatientDoctorMappingSerializer(mappings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Patient.DoesNotExist:
        return Response({'error': 'Patient not found'}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_mapping(request, pk):
    try:
        mapping = PatientDoctorMapping.objects.get(pk=pk, patient__created_by=request.user)
        mapping.is_active = False
        mapping.save()
        return Response({'message': 'Doctor assignment removed successfully'}, 
                       status=status.HTTP_204_NO_CONTENT)
    except PatientDoctorMapping.DoesNotExist:
        return Response({'error': 'Mapping not found'}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)