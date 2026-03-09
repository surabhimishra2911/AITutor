using System;
using System.ComponentModel.DataAnnotations;

namespace AITutor.Api.Models;

public class Board
{
    [Key]
    public string Id { get; set; } = string.Empty;
    public string Name { get; set; } = string.Empty;
    public string Country { get; set; } = "India";
    public string Website { get; set; } = string.Empty;
}

public class SyllabusEntry
{
    public int Id { get; set; }
    public string BoardId { get; set; } = string.Empty;
    public int Grade { get; set; }
    public string Subject { get; set; } = string.Empty;
    public int UnitNumber { get; set; }
    public string UnitName { get; set; } = string.Empty;
    public int ChapterNumber { get; set; }
    public string ChapterName { get; set; } = string.Empty;
    public string TextbookName { get; set; } = string.Empty;
    public string Weightage { get; set; } = string.Empty;
}

public class Topic
{
    public int Id { get; set; }
    public int SyllabusEntryId { get; set; }
    public string Name { get; set; } = string.Empty;
    public int Order { get; set; }
    public int EstimatedHours { get; set; } = 1;
    public string Difficulty { get; set; } = "medium";
    public string PrerequisitesJson { get; set; } = "[]"; // JSON array of topic IDs
}

public class Content
{
    [Key]
    public string Id { get; set; } = string.Empty;
    public int TopicId { get; set; }
    public string ContentType { get; set; } = "textbook"; // textbook, video, practice
    public string ContentText { get; set; } = string.Empty;
    public int PageNumber { get; set; }
    public bool HasDiagrams { get; set; }
    public string SourceFile { get; set; } = string.Empty;
    public string Language { get; set; } = "English";
}

public class StudentProfile
{
    [Key]
    public string DeviceId { get; set; } = string.Empty;
    public string Board { get; set; } = string.Empty;
    public int ClassLevel { get; set; }
    public string Subject { get; set; } = string.Empty;
    public string Chapter { get; set; } = string.Empty;
    public DateTimeOffset UpdatedAt { get; set; }
}

public class ProgressSnapshot
{
    [Key]
    public string DeviceId { get; set; } = string.Empty;
    public int QuestionsAsked { get; set; }
    public string ChaptersVisitedJson { get; set; } = "[]";
    public string LastActivityLabel { get; set; } = string.Empty;
    public DateTimeOffset UpdatedAt { get; set; }
}

