import pytest
from src.enrollment import Enrollment
from src.student import Student
from src.course import Course


class TestEnrollment:
    def setup_method(self):
        """Create test data before each test"""
        # Create a student
        self.student = Student(
            user_id="S001",
            name="Alice",
            email="alice@uni.ac.za",
            password="pass123",
            student_id="STU001",
            year=1
        )
        
        # Create a course
        self.course = Course(
            course_id="C001",
            name="Computer Science 101",
            description="Introduction to CS"
        )
        
        # Create enrollment
        self.enrollment = Enrollment(
            enrollment_id="E001",
            student=self.student,
            course=self.course
        )
    
    def test_drop_already_dropped_enrollment_raises_error(self):
        """Test that dropping an already dropped enrollment raises ValueError"""
        self.enrollment.drop()
        assert self.enrollment.status == "DROPPED"
        
        with pytest.raises(ValueError) as exc_info:
            self.enrollment.drop()
        
        assert "Cannot drop enrollment" in str(exc_info.value)
    
    def test_drop_completed_enrollment_raises_error(self):
        """Test that dropping a completed enrollment raises ValueError"""
        self.enrollment.complete()
        assert self.enrollment.status == "COMPLETED"
        
        with pytest.raises(ValueError) as exc_info:
            self.enrollment.drop()
        
        assert "Cannot drop enrollment" in str(exc_info.value)
    
    def test_complete_already_completed_enrollment_raises_error(self):
        """Test that completing an already completed enrollment raises ValueError"""
        self.enrollment.complete()
        assert self.enrollment.status == "COMPLETED"
        
        with pytest.raises(ValueError) as exc_info:
            self.enrollment.complete()
        
        assert "Cannot complete enrollment" in str(exc_info.value)
    
    def test_complete_dropped_enrollment_raises_error(self):
        """Test that completing a dropped enrollment raises ValueError"""
        self.enrollment.drop()
        assert self.enrollment.status == "DROPPED"
        
        with pytest.raises(ValueError) as exc_info:
            self.enrollment.complete()
        
        assert "Cannot complete enrollment" in str(exc_info.value)
    
    def test_get_status_returns_correct_status(self):
        """Test that get_status() returns the current status"""
        assert self.enrollment.get_status() == "ACTIVE"
        
        self.enrollment.drop()
        assert self.enrollment.get_status() == "DROPPED"
        
        enrollment2 = Enrollment(
            enrollment_id="E002",
            student=self.student,
            course=self.course
        )
        enrollment2.complete()
        assert enrollment2.get_status() == "COMPLETED"
    
    def test_enrollment_id_property(self):
        """Test that enrollment_id property returns correct ID"""
        assert self.enrollment.enrollment_id == "E001"
    
    def test_status_property(self):
        """Test that status property returns current status"""
        assert self.enrollment.status == "ACTIVE"
        
        self.enrollment.drop()
        assert self.enrollment.status == "DROPPED"
    
    def test_repr_method(self):
        """Test that __repr__ returns string representation"""
        repr_string = repr(self.enrollment)
        
        assert "Enrollment" in repr_string
        assert "E001" in repr_string
        assert self.student.name in repr_string
        assert "ACTIVE" in repr_string