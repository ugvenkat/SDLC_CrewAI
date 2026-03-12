using Microsoft.Extensions.Logging;
using Moq;
using Xunit;
using BookStore.Services;
using BookStore.Models;
using BookStore.Repositories;
using BookStore.DTOs;
using System.Threading.Tasks;
using System.Collections.Generic;
using BCrypt.Net;

namespace BookStore.Tests.Services
{
    public class UserServiceTests
    {
        private readonly Mock<IUserRepository> _mockUserRepository;
        private readonly Mock<ILogger<UserService>> _mockLogger;
        private readonly UserService _userService;

        public UserServiceTests()
        {
            _mockUserRepository = new Mock<IUserRepository>();
            _mockLogger = new Mock<ILogger<UserService>>();
            _userService = new UserService(_mockUserRepository.Object, _mockLogger.Object);
        }

        [Fact]
        public async Task RegisterUserAsync_ValidUser_ReturnsSuccessResult()
        {
            // Arrange
            var registerDto = new UserRegistrationDto
            {
                FirstName = "John",
                LastName = "Doe",
                Email = "john.doe@example.com",
                Password = "Password123!"
            };

            _mockUserRepository.Setup(x => x.GetByEmailAsync(registerDto.Email))
                .ReturnsAsync((User)null);
            
            _mockUserRepository.Setup(x => x.CreateAsync(It.IsAny<User>()))
                .ReturnsAsync(new User 
                { 
                    Id = 1, 
                    Email = registerDto.Email,
                    FirstName = registerDto.FirstName,
                    LastName = registerDto.LastName
                });

            // Act
            var result = await _userService.RegisterUserAsync(registerDto);

            // Assert
            Assert.True(result.Success);
            Assert.NotNull(result.Data);
            Assert.Equal(registerDto.Email, result.Data.Email);
            _mockUserRepository.Verify(x => x.CreateAsync(It.IsAny<User>()), Times.Once);
        }

        [Fact]
        public async Task RegisterUserAsync_ExistingEmail_ReturnsFailureResult()
        {
            // Arrange
            var registerDto = new UserRegistrationDto
            {
                FirstName = "John",
                LastName = "Doe",
                Email = "existing@example.com",
                Password = "Password123!"
            };

            var existingUser = new User { Id = 1, Email = registerDto.Email };
            _mockUserRepository.Setup(x => x.GetByEmailAsync(registerDto.Email))
                .ReturnsAsync(existingUser);

            // Act
            var result = await _userService.RegisterUserAsync(registerDto);

            // Assert
            Assert.False(result.Success);
            Assert.Equal("Email already exists", result.Message);
            _mockUserRepository.Verify(x => x.CreateAsync(It.IsAny<User>()), Times.Never);
        }

        [Theory]
        [InlineData("")]
        [InlineData("invalid-email")]
        [InlineData("@example.com")]
        [InlineData("user@")]
        public async Task RegisterUserAsync_InvalidEmail_ReturnsFailureResult(string email)
        {
            // Arrange
            var registerDto = new UserRegistrationDto
            {
                FirstName = "John",
                LastName = "Doe",
                Email = email,
                Password = "Password123!"
            };

            // Act
            var result = await _userService.RegisterUserAsync(registerDto);

            // Assert
            Assert.False(result.Success);
            Assert.Contains("Invalid email format", result.Message);
        }

        [Theory]
        [InlineData("123")]
        [InlineData("password")]
        [InlineData("PASSWORD")]
        [InlineData("Password")]
        [InlineData("12345678")]
        public async Task RegisterUserAsync_WeakPassword_ReturnsFailureResult(string password)
        {
            // Arrange
            var registerDto = new UserRegistrationDto
            {
                FirstName = "John",
                LastName = "Doe",
                Email = "john.doe@example.com",
                Password = password
            };

            // Act
            var result = await _userService.RegisterUserAsync(registerDto);

            // Assert
            Assert.False(result.Success);
            Assert.Contains("Password must meet complexity requirements", result.Message);
        }

        [Fact]
        public async Task AuthenticateAsync_ValidCredentials_ReturnsSuccessResult()
        {
            // Arrange
            var email = "john.doe@example.com";
            var password = "Password123!";
            var hashedPassword = BCrypt.Net.BCrypt.HashPassword(password);

            var user = new User
            {
                Id = 1,
                Email = email,
                PasswordHash = hashedPassword,
                FirstName = "John",
                LastName = "Doe",
                IsActive = true
            };

            _mockUserRepository.Setup(x => x.GetByEmailAsync(email))
                .ReturnsAsync(user);

            // Act
            var result = await _userService.AuthenticateAsync(email, password);

            // Assert
            Assert.True(result.Success);
            Assert.NotNull(result.Data);
            Assert.Equal(email, result.Data.Email);
        }

        [Fact]
        public async Task AuthenticateAsync_InvalidCredentials_ReturnsFailureResult()
        {
            // Arrange
            var email = "john.doe@example.com";
            var password = "WrongPassword";

            _mockUserRepository.Setup(x => x.GetByEmailAsync(email))
                .ReturnsAsync((User)null);

            // Act
            var result = await _userService.AuthenticateAsync(email, password);

            // Assert
            Assert.False(result.Success);
            Assert.Equal("Invalid credentials", result.Message);
        }

        [Fact]
        public async Task AuthenticateAsync_InactiveUser_ReturnsFailureResult()
        {
            // Arrange
            var email = "john.doe@example.com";
            var password = "Password123!";
            var hashedPassword = BCrypt.Net.BCrypt.HashPassword(password);

            var user = new User
            {
                Id = 1,
                Email = email,
                PasswordHash = hashedPassword,
                IsActive = false
            };

            _mockUserRepository.Setup(x => x.GetByEmailAsync(email))
                .ReturnsAsync(user);

            // Act
            var result = await _userService.AuthenticateAsync(email, password);

            // Assert
            Assert.False(result.Success);
            Assert.Equal("Account is inactive", result.Message);
        }
    }
}