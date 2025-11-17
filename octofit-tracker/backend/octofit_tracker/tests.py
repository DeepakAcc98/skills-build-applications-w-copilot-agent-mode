from django.test import TestCase
from .models import User, Team, Activity, Workout, Leaderboard

class ModelTests(TestCase):
    def test_team_creation(self):
        team = Team.objects.create(name='Avengers', universe='Marvel')
        self.assertEqual(team.name, 'Avengers')

    def test_user_creation(self):
        team = Team.objects.create(name='Justice League', universe='DC')
        user = User.objects.create(email='batman@dc.com', name='Batman', team=team)
        self.assertEqual(user.name, 'Batman')

    def test_activity_creation(self):
        team = Team.objects.create(name='X-Men', universe='Marvel')
        user = User.objects.create(email='logan@marvel.com', name='Logan', team=team)
        activity = Activity.objects.create(user=user, type='Running', duration=30, date='2025-11-17')
        self.assertEqual(activity.type, 'Running')

    def test_workout_creation(self):
        workout = Workout.objects.create(name='Pushups', description='Upper body', suggested_for='All')
        self.assertEqual(workout.name, 'Pushups')

    def test_leaderboard_creation(self):
        team = Team.objects.create(name='Guardians', universe='Marvel')
        leaderboard = Leaderboard.objects.create(team=team, points=100, week='2025-W46')
        self.assertEqual(leaderboard.points, 100)
