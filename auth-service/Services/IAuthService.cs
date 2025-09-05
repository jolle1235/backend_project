using AuthService.Models;

namespace AuthService.Services;

public interface IAuthService
{
    bool TryRegister(string username, string password);
    bool ValidateCredentials(string username, string password);
    string GenerateJwtToken(string username);
    (bool IsValid, string? Username) ValidateToken(string token);
}


