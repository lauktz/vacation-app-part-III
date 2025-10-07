from flask import Blueprint
from controllers.statistics_controller import StatisticsController
from auth_decorator import require_admin

statistics_bp = Blueprint('statistics', __name__)

@statistics_bp.route('/api/statistics/vacations', methods=['GET'])
@require_admin
def get_vacation_stats():
    """
    Get statistics about past, ongoing, and future vacations
    Only accessible to admin users
    """
    return StatisticsController.get_vacation_stats()

@statistics_bp.route('/api/statistics/users', methods=['GET'])
@require_admin
def get_total_users():
    """
    Get total number of users in the system
    Only accessible to admin users
    """
    return StatisticsController.get_total_users()

@statistics_bp.route('/api/statistics/likes', methods=['GET'])
@require_admin
def get_total_likes():
    """
    Get total number of likes in the system
    Only accessible to admin users
    """
    return StatisticsController.get_total_likes()

@statistics_bp.route('/api/statistics/likes-per-destination', methods=['GET'])
@require_admin
def get_likes_per_destination():
    """
    Get distribution of likes per vacation destination
    Only accessible to admin users
    """
    return StatisticsController.get_likes_per_destination()

