# Interface Design & Wireframe

## Overview
This document outlines the visual layout and user interface design for the AI-Powered Text Summarizer web application.

## Layout Structure

```
┌─────────────────────────────────────────────────────────────┐
│                    HEADER SECTION                            │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  📄 AI Text Summarizer                                │  │
│  │  Upload a TXT file to generate an AI-powered summary  │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                    MAIN CONTENT AREA                         │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │         FILE UPLOAD SECTION                          │  │
│  │  ┌──────────────────────────────────────────────┐   │  │
│  │  │                                              │   │  │
│  │  │         📁 Drag & Drop Zone                  │   │  │
│  │  │         or click to browse                   │   │  │
│  │  │                                              │   │  │
│  │  │         [Choose TXT File] button             │   │  │
│  │  │                                              │   │  │
│  │  └──────────────────────────────────────────────┘   │  │
│  │                                                      │  │
│  │  Selected File: [filename.txt] [Remove]            │  │
│  │                                                      │  │
│  │  [Upload & Summarize] button                        │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │         ORIGINAL CONTENT DISPLAY                     │  │
│  │  ┌──────────────────────────────────────────────┐   │  │
│  │  │  Original Text                                │   │  │
│  │  │  ──────────────────────────────────────────── │   │  │
│  │  │                                               │   │  │
│  │  │  [Scrollable text content area]              │   │  │
│  │  │                                               │   │  │
│  │  └──────────────────────────────────────────────┘   │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │         SUMMARIZED OUTPUT DISPLAY                     │  │
│  │  ┌──────────────────────────────────────────────┐   │  │
│  │  │  AI Summary                    [Copy] button │   │  │
│  │  │  ──────────────────────────────────────────── │   │  │
│  │  │                                               │   │  │
│  │  │  [Generated summary text area]               │   │  │
│  │  │                                               │   │  │
│  │  └──────────────────────────────────────────────┘   │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                              │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                    FOOTER SECTION                            │
│  Powered by Groq LLM API                                    │
└─────────────────────────────────────────────────────────────┘
```

## Component Details

### 1. Header Section
- **Purpose**: Branding and introduction
- **Elements**:
  - Application title: "AI Text Summarizer"
  - Brief description: "Upload a TXT file to generate an AI-powered summary"
  - Clean, centered layout

### 2. File Upload Section
- **Purpose**: Primary user interaction point
- **Elements**:
  - Drag-and-drop zone (visual box with dashed border)
  - "Choose TXT File" button (alternative to drag-and-drop)
  - File name display when file is selected
  - "Remove" button to clear selection
  - "Upload & Summarize" primary action button
- **Visual States**:
  - Default: Empty drop zone
  - Hover: Highlighted border
  - File Selected: Shows filename with remove option
  - Uploading: Loading spinner/indicator

### 3. Original Content Display
- **Purpose**: Show uploaded file content
- **Elements**:
  - Section title: "Original Text"
  - Scrollable text area (read-only)
  - Character/word count (optional)
- **Visibility**: Only shown after file upload

### 4. Summarized Output Display
- **Purpose**: Display AI-generated summary
- **Elements**:
  - Section title: "AI Summary"
  - "Copy" button (top-right of summary box)
  - Scrollable text area (read-only, styled differently from original)
  - Success message when copied
- **Visibility**: Only shown after summary generation
- **Loading State**: Shows spinner/loading indicator during API call

### 5. Footer Section
- **Purpose**: Attribution
- **Elements**:
  - "Powered by Groq LLM API" text
  - Minimal, unobtrusive design

## Visual Design Principles

### Color Scheme
- **Primary**: Modern blue (#4A90E2) for buttons and accents
- **Secondary**: Light gray (#F5F5F5) for backgrounds
- **Text**: Dark gray (#333333) for readability
- **Success**: Green (#28A745) for success messages
- **Error**: Red (#DC3545) for error messages

### Typography
- **Headers**: Sans-serif, bold (e.g., Arial, Helvetica, or system fonts)
- **Body**: Sans-serif, regular weight
- **Code/File names**: Monospace font

### Spacing
- Generous padding and margins for clean appearance
- Consistent spacing between sections (2rem minimum)
- Comfortable line height for text readability

### Responsive Design
- Mobile-first approach
- Breakpoints:
  - Mobile: < 768px (single column, stacked layout)
  - Tablet: 768px - 1024px (adjusted spacing)
  - Desktop: > 1024px (full width, side-by-side display for original/summary)

## User Flow

1. **Initial State**: User sees upload section only
2. **File Selection**: User selects/ drags file → File name appears
3. **Upload**: User clicks "Upload & Summarize" → Loading indicator appears
4. **Processing**: Application reads file and calls Groq API
5. **Results**: Both original and summary sections appear with content
6. **Interaction**: User can copy summary, upload new file, or clear

## Interactive Elements

### Buttons
- **Primary Button** ("Upload & Summarize"):
  - Prominent, centered
  - Blue background, white text
  - Hover: Darker shade
  - Disabled state: Grayed out during processing

- **Secondary Buttons** ("Choose File", "Remove", "Copy"):
  - Outlined style
  - Hover: Background fill
  - Active: Pressed effect

### File Upload Zone
- Dashed border (2px, gray)
- Hover: Solid border, light background
- Drag-over: Highlighted with primary color
- Clickable area for file browser

### Text Areas
- Light background (#FAFAFA)
- Border: 1px solid #E0E0E0
- Rounded corners (4px)
- Padding: 1rem
- Scrollable when content exceeds visible area

## Error Handling UI

- **Error Messages**: Red text, displayed prominently
- **Validation**: Inline feedback for file type/size errors
- **API Errors**: User-friendly error messages with retry option

## Loading States

- **Spinner**: Centered, animated loading indicator
- **Progress**: Optional progress bar for large files
- **Disabled UI**: Gray out interactive elements during processing
