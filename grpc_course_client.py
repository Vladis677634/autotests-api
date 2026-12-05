import grpc

import course_service_pb2
import course_service_pb2_grpc

with grpc.insecure_channel("localhost:50051") as channel:
    stub = course_service_pb2_grpc.CourseServiceStub(channel)
    request = course_service_pb2.GetCourseRequest(course_id="api-course")
    response = stub.GetCourse(request, timeout=5)
    print(response)
