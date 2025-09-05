using AuthService.Models;
using AuthService.Services;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace AuthService.Controllers;

[ApiController]
[Route("/")]
public class AuthController : ControllerBase
{
    private readonly IAuthService _authService;

    public AuthController(IAuthService authService)
    {
        _authService = authService;
    }

    [HttpGet("health")]
    public IActionResult Health() => Ok(new { status = "ok" });

    [HttpPost("register")]
    [AllowAnonymous]
    public IActionResult Register([FromBody] RegisterRequest request)
    {
        if (!_authService.TryRegister(request.Username, request.Password))
        {
            return Conflict(new { message = "User already exists or invalid input." });
        }
        return StatusCode(201);
    }

    [HttpPost("login")]
    [AllowAnonymous]
    public IActionResult Login([FromBody] LoginRequest request)
    {
        if (!_authService.ValidateCredentials(request.Username, request.Password))
        {
            return Unauthorized(new { message = "Invalid credentials." });
        }
        var token = _authService.GenerateJwtToken(request.Username);
        return Ok(new { token });
    }

    [HttpPost("validate")]
    [AllowAnonymous]
    public IActionResult Validate([FromBody] ValidateRequest request)
    {
        var result = _authService.ValidateToken(request.Token);
        return Ok(new { valid = result.IsValid, username = result.Username });
    }
}


