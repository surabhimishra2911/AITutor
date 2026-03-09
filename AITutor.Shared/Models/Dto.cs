using System;
using System.Text.Json.Serialization;

namespace AITutor.Shared.Models;

public class BoardDto
{
    public string Id { get; set; } = string.Empty;
    public string Name { get; set; } = string.Empty;
    public string Website { get; set; } = string.Empty;
}

public class SyllabusDto
{
    public string Subject { get; set; } = string.Empty;
    public string TextbookName { get; set; } = string.Empty;
    public List<UnitDto> Units { get; set; } = new();
}

public class UnitDto
{
    public int Number { get; set; }
    public string Name { get; set; } = string.Empty;
    public string Weightage { get; set; } = string.Empty;
    public List<ChapterDto> Chapters { get; set; } = new();
}

public class ChapterDto
{
    public int Number { get; set; }
    public string Name { get; set; } = string.Empty;
    public List<string> Topics { get; set; } = new();
    public int EstimatedHours { get; set; }
    public string Difficulty { get; set; } = "medium";
}

public class StudentProfileDto
{
    [JsonPropertyName("deviceId")]
    public string DeviceId { get; set; } = string.Empty;
    [JsonPropertyName("email")]
    public string? Email { get; set; }
    [JsonPropertyName("pin")]
    public string? Pin { get; set; }
    [JsonPropertyName("board")]
    public string Board { get; set; } = string.Empty;
    [JsonPropertyName("classLevel")]
    public int ClassLevel { get; set; }
    [JsonPropertyName("subject")]
    public string Subject { get; set; } = string.Empty;
    [JsonPropertyName("chapter")]
    public string Chapter { get; set; } = string.Empty;
    [JsonPropertyName("selectedSubjects")]
    public List<string> SelectedSubjects { get; set; } = new();
    [JsonPropertyName("updatedAt")]
    public DateTimeOffset UpdatedAt { get; set; }
}

public class AuthRequestDto
{
    [JsonPropertyName("email")]
    public string Email { get; set; } = string.Empty;
    [JsonPropertyName("pin")]
    public string Pin { get; set; } = string.Empty;
    [JsonPropertyName("deviceId")]
    public string? DeviceId { get; set; }
}

public class ProgressSnapshotDto
{
    [JsonPropertyName("deviceId")]
    public string DeviceId { get; set; } = string.Empty;
    [JsonPropertyName("questionsAsked")]
    public int QuestionsAsked { get; set; }
    [JsonPropertyName("chaptersVisitedJson")]
    public string ChaptersVisitedJson { get; set; } = "[]";
    [JsonPropertyName("lastActivityLabel")]
    public string LastActivityLabel { get; set; } = string.Empty;
    [JsonPropertyName("updatedAt")]
    public DateTimeOffset UpdatedAt { get; set; }
}


public class ChatRequestDto
{
    [JsonPropertyName("deviceId")]
    public string DeviceId { get; set; } = string.Empty;
    [JsonPropertyName("message")]
    public string Message { get; set; } = string.Empty;
    [JsonPropertyName("board")]
    public string Board { get; set; } = string.Empty;
    [JsonPropertyName("classLevel")]
    public int ClassLevel { get; set; }
    [JsonPropertyName("subject")]
    public string Subject { get; set; } = string.Empty;
    [JsonPropertyName("chapter")]
    public string Chapter { get; set; } = string.Empty;
    [JsonPropertyName("language")]
    public string Language { get; set; } = "en";
}

public class ChatResponseDto
{
    [JsonPropertyName("reply")]
    public string Reply { get; set; } = string.Empty;
    [JsonPropertyName("at")]
    public DateTimeOffset At { get; set; }
}

public class FeedbackRequestDto
{
    [JsonPropertyName("deviceId")]
    public string DeviceId { get; set; } = string.Empty;
    [JsonPropertyName("message")]
    public string Message { get; set; } = string.Empty; // The AI response text
    [JsonPropertyName("feedback")]
    public string Feedback { get; set; } = string.Empty; // very-good, good, not-satisfied
    [JsonPropertyName("board")]
    public string Board { get; set; } = string.Empty;
    [JsonPropertyName("classLevel")]
    public int ClassLevel { get; set; }
    [JsonPropertyName("subject")]
    public string Subject { get; set; } = string.Empty;
    [JsonPropertyName("chapter")]
    public string Chapter { get; set; } = string.Empty;
}

public class TranslateRequestDto
{
    [JsonPropertyName("text")]
    public string Text { get; set; } = string.Empty;
    [JsonPropertyName("targetLanguage")]
    public string TargetLanguage { get; set; } = string.Empty;
}

public class TTSRequestDto
{
    [JsonPropertyName("text")]
    public string Text { get; set; } = string.Empty;
    [JsonPropertyName("language")]
    public string Language { get; set; } = "en";
}
