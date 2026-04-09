from django.core.management.base import BaseCommand
from accounts.models import CustomUser

class Command(BaseCommand):
    help = 'Seeds student data collected from GMIT Placement Cell'

    def handle(self, *args, **options):
        students = [
            {'name': 'Abhinandan V S', 'USN': '4GM18IS001'},
            {'name': 'Aishwarya S Yeli', 'USN': '4GM18IS002'},
            {'name': 'Aishwarya Varma B M', 'USN': '4GM18IS003'},
            {'name': 'Akash Y S', 'USN': '4GM18IS004'},
            {'name': 'Amruth Kumar M V', 'USN': '4GM18IS006'},
            {'name': 'Anush S Patange', 'USN': '4GM18IS007'},
            {'name': 'Bhoomika V', 'USN': '4GM18IS008'},
            {'name': 'Chandrika S R', 'USN': '4GM18IS009'},
            {'name': 'Deeksha M Pallagatti', 'USN': '4GM18IS012'},
            {'name': 'Deepak N A', 'USN': '4GM18IS013'},
            {'name': 'Diksha M M', 'USN': '4GM18IS014'},
            {'name': 'Gururaj Appasaheb Dalawai', 'USN': '4GM18IS015'},
            {'name': 'Harsha S V', 'USN': '4GM18IS017'},
            {'name': 'Hima R', 'USN': '4GM18IS018'},
            {'name': 'Indulaxmi H C', 'USN': '4GM18IS019'},
            {'name': 'Jansy K S', 'USN': '4GM18IS020'},
            {'name': 'Junaid Ahmed', 'USN': '4GM18IS021'},
        ]

        count = 0
        for student_data in students:
            if not CustomUser.objects.filter(USN=student_data['USN']).exists():
                user = CustomUser.objects.create_user(
                    USN=student_data['USN'],
                    name=student_data['name'],
                    password='Gmit@123'  # Default password for all students
                )
                count += 1
        
        self.stdout.write(self.style.SUCCESS(f'Successfully seeded {count} GMIT students! (Default password: Gmit@123)'))
