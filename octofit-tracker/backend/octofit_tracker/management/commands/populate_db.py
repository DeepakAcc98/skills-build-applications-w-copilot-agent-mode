from django.core.management.base import BaseCommand
from octofit_tracker.models import User, Team, Activity, Workout, Leaderboard
from django.utils import timezone

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        # Clear existing data
        Activity.objects.all().delete()
        Leaderboard.objects.all().delete()
        Workout.objects.all().delete()
        User.objects.all().delete()
        Team.objects.all().delete()

        # Teams
        marvel = Team.objects.create(name='Avengers', universe='Marvel')
        dc = Team.objects.create(name='Justice League', universe='DC')

        # Users
        tony = User.objects.create(email='tony@marvel.com', name='Tony Stark', team=marvel)
        steve = User.objects.create(email='steve@marvel.com', name='Steve Rogers', team=marvel)
        bruce = User.objects.create(email='bruce@dc.com', name='Bruce Wayne', team=dc)
        clark = User.objects.create(email='clark@dc.com', name='Clark Kent', team=dc)

        # Activities
        Activity.objects.create(user=tony, type='Running', duration=30, date=timezone.now().date())
        Activity.objects.create(user=steve, type='Cycling', duration=45, date=timezone.now().date())
        Activity.objects.create(user=bruce, type='Swimming', duration=60, date=timezone.now().date())
        Activity.objects.create(user=clark, type='Yoga', duration=20, date=timezone.now().date())

        # Workouts
        Workout.objects.create(name='Pushups', description='Upper body strength', suggested_for='All')
        Workout.objects.create(name='Squats', description='Lower body strength', suggested_for='All')

        # Leaderboard
        Leaderboard.objects.create(team=marvel, points=150, week='2025-W46')
        Leaderboard.objects.create(team=dc, points=120, week='2025-W46')

        self.stdout.write(self.style.SUCCESS('octofit_db populated with test data!'))
