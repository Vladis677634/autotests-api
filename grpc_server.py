from concurrent import futures

import grpc

import user_service_pb2
import user_service_pb2_grpc


class UserService(user_service_pb2_grpc.UserServiceServicer):
    def GetUser(self, request, context):
        return user_service_pb2.GetUserResponse(
            message=f"Привет, {request.username}!"
        )


def serve():
    address = "127.0.0.1:50051"
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    user_service_pb2_grpc.add_UserServiceServicer_to_server(UserService(), server)
    server.add_insecure_port(address)
    server.start()
    print(f"gRPC-сервер запущен на {address}")
    server.wait_for_termination()


if __name__ == "__main__":
    serve()
