from.models import Post,User, Like, Comment
from .serializers import LoginSerializer, PostSerializer, UserSerializer, LikeSerializer, CommentSerializer,CommentCreateSerializer
from rest_framework import filters, viewsets,generics,permissions
from rest_framework import permissions

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView,TokenVerifyView,TokenBlacklistView
from rest_framework_simplejwt.tokens import RefreshToken
# import django_filters.rest_framework as filters
# class PostListView(ListAPIView):
#     queryset = Post.objects.all()
#     serializer_class = PostSerializer

# class PostDetailView(ListAPIView):
#     queryset = Post.objects.all()
#     serializer_class = PostSerializer

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer 
    permission_classes=[permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend,filters.SearchFilter,filters.OrderingFilter]
    search_fields = ['title', 'content',"id","user__username"]
    filterset_fields = ['title', 'content']

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
        
       
   
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['username', 'email']
    

    def get_permissions(self):
        if self.action == "create":
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]
    def get_queryset(self):
        if self.request.user.is_authenticated:
            return User.objects.all()
        return User.objects.none()
class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer
    permission_classes = [permissions.AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.validated_data["user"]

        refresh = RefreshToken.for_user(user)

        return Response({
            "user": UserSerializer(user).data,
            "refresh": str(refresh),
            "access": str(refresh.access_token),
        })
class LogoutView(generics.GenericAPIView):
    """
    Takes refresh token and blacklists it
    """
    def post(self, request, *args, **kwargs):
        try:
            refresh_token = request.data.get("refresh")

            if not refresh_token:
                return Response(
                    {"error": "Refresh token required"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            token = RefreshToken(refresh_token)
            token.blacklist()

            return Response(
                {"message": "Logout successful"},
                status=status.HTTP_200_OK
            )

        except Exception:
            return Response(
                {"error": "Invalid or expired token"},
                status=status.HTTP_400_BAD_REQUEST
            )        




class LikeToggleAPIView(generics.GenericAPIView):
    serializer_class = LikeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, post_id):
        user = request.user

        try:
            post = Post.objects.get(id=post_id)
        except Post.DoesNotExist:
            return Response({"error": "Post not found"}, status=404)

        like = Like.objects.filter(user=user, post=post).first()

        if like:
            like.delete()
            return Response(
                {
                    "message": "Unliked",
                    "total_likes": Like.objects.filter(post=post).count()
                },
                status=status.HTTP_200_OK
            )
        else:
            Like.objects.create(user=user, post=post)
            return Response(
                {
                    "message": "Liked",
                    "total_likes": Like.objects.filter(post=post).count()
                },
                status=status.HTTP_201_CREATED
            )            
class PostLikeCountAPIView(generics.GenericAPIView):
    serializer_class = LikeSerializer  # only for schema

    def get(self, request, post_id):
        total_likes = Like.objects.filter(post_id=post_id).count()

        return Response(
            {
                "post_id": post_id,
                "total_likes": total_likes
            },
            status=status.HTTP_200_OK
        )

class CommentCreateAPIView(generics.CreateAPIView):
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)

        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)
class CommentListAPIView(APIView):
    permission_classes = [permissions.AllowAny]
    def get(self, request, post_id):
        comments = Comment.objects.filter(
            post_id=post_id,
            parent=None
        ).select_related('user').prefetch_related('replies')

        serializer = CommentSerializer(comments, many=True)
        return Response(serializer.data)
class CommentDeleteAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def delete(self, request, comment_id):
        try:
            comment = Comment.objects.get(id=comment_id, user=request.user)
        except Comment.DoesNotExist:
            return Response({"error": "Not found"}, status=404)

        comment.delete()
        return Response({"message": "Deleted"}, status=204)
class CommentUpdateAPIView(generics.GenericAPIView):
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]
   
    def put(self, request, comment_id):
        serializer = self.get_serializer(data=request.data)
        try:
            comment = Comment.objects.get(id=comment_id, user=request.user)
        except Comment.DoesNotExist:
            return Response({"error": "Not found"}, status=404)
        serializer = CommentCreateSerializer(comment, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)
    
class PostBulkCreateAPIView(generics.GenericAPIView):
    serializer_class = PostSerializer
    permission_classes = [permissions.AllowAny]
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data, many=True)
        serializer.is_valid(raise_exception=True)
        self.perform_bulk_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    def perform_bulk_create(self, serializer):
        serializer.save()
class UserBulkCreateAPIView(generics.GenericAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data, many=True)
        serializer.is_valid(raise_exception=True)
        self.perform_bulk_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    def perform_bulk_create(self, serializer):
        serializer.save()