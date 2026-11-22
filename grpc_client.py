import grpc

import user_service_pb2
import user_service_pb2_grpc

with grpc.insecure_channel("127.0.0.1:50051") as channel:
    stub = user_service_pb2_grpc.UserServiceStub(channel)
    request = user_service_pb2.GetUserRequest(username="Alice")
    response = stub.GetUser(request, timeout=5)
    print(response.message)
