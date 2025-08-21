from flask import Blueprint, request, jsonify
from models.student_model import (
    get_all_students,
    get_student_by_id,
    add_student,
    update_student,
    delete_student
)

student_bp = Blueprint("student_bp", __name__)
valid_grades = ["A", "B", "C", "D"]

@student_bp.route("/", methods=["GET"])
def get_students():
    return jsonify(get_all_students()), 200

@student_bp.route("/<int:student_id>", methods=["GET"])
def get_student(student_id):
    student = get_student_by_id(student_id)
    if student:
        return jsonify(student), 200
    return jsonify({"error": "Student not found"}), 404

@student_bp.route("/", methods=["POST"])
def create_student():
    data = request.get_json()
    if not data or "name" not in data or "roll" not in data or "grade" not in data:
        return jsonify({"error": "Missing required fields"}), 400
    if data["grade"] not in valid_grades:
        return jsonify({"error": "Invalid grade. Must be A, B, C, or D"}), 400
    student = add_student(data)
    return jsonify({"message": "Student added successfully", "student": student}), 201

@student_bp.route("/<int:student_id>", methods=["PUT"])
def update_student_data(student_id):
    data = request.get_json()
    if "grade" in data and data["grade"] not in valid_grades:
        return jsonify({"error": "Invalid grade. Must be A, B, C, or D"}), 400
    student = update_student(student_id, data)
    if student:
        return jsonify({"message": "Student updated successfully", "student": student}), 200
    return jsonify({"error": "Student not found"}), 404

@student_bp.route("/<int:student_id>", methods=["DELETE"])
def remove_student(student_id):
    success = delete_student(student_id)
    if success:
        return jsonify({"message": "Student deleted successfully"}), 200
    return jsonify({"error": "Student not found"}), 404
