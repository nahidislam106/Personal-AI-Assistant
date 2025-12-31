# Visual Guide & Screenshots

This document describes the visual elements and UI/UX of the Personal AI Assistant.

## 🎨 Color Scheme

### Primary Colors
- **Purple Gradient**: `#667eea` → `#764ba2` (Header, Send button, User messages)
- **Light Gray**: `#f8f9fa` (Chat background)
- **White**: `#ffffff` (Assistant messages, Input field)
- **Dark Gray**: `#202124` (Text)

### Accent Colors
- **Success**: `#4caf50`
- **Error**: `#f44336`
- **Info**: `#2196f3`
- **Source Tags**: `#e8eaed`

## 📱 UI Components

### 1. Chat Header
```
┌────────────────────────────────────────────┐
│ 💬 Personal AI Assistant                   │
│ Ask me anything about my personal data     │
└────────────────────────────────────────────┘
```
- Purple gradient background
- White text
- Centered content
- Shadow effect for depth

### 2. Message Bubbles

**User Message:**
```
                        ┌──────────────────┐
                        │ Your message     │
                        │ appears here     │
                        └──────────────────┘
```
- Purple gradient background
- White text
- Right-aligned
- Rounded corners (bottom-right is sharper)

**Assistant Message:**
```
┌──────────────────┐
│ AI response      │
│ appears here     │
│                  │
│ Sources: profile │
└──────────────────┘
```
- Light gray background
- Dark text
- Left-aligned
- Source tags at bottom
- Rounded corners (bottom-left is sharper)

### 3. Loading Animation
```
●  ●  ●
```
- Three dots bouncing
- Smooth animation
- Gray color
- Appears in assistant message bubble

### 4. Input Field
```
┌─────────────────────────────────────────┐   ┌──┐
│ Type your message...                    │   │ ↗│
└─────────────────────────────────────────┘   └──┘
```
- White background
- Rounded border
- Blue border on focus
- Purple circular send button
- Send icon (arrow)

### 5. Suggested Questions
```
┌──────────────────────────────┐
│ Tell me about yourself       │
└──────────────────────────────┘

┌──────────────────────────────┐
│ What are your skills?        │
└──────────────────────────────┘
```
- White cards
- Light border
- Hover effect (lift + shadow)
- Grid layout (responsive)

## 🎭 Animations

### Message Entry
- **Slide up** from bottom
- **Fade in** opacity 0 → 1
- Duration: 300ms
- Easing: ease-out

### Loading Dots
- **Bounce** animation
- Each dot has delay
- Infinite loop
- Duration: 1.4s

### Button Hover
- **Scale up** 1.0 → 1.05
- **Shadow increase**
- Duration: 200ms
- Smooth transition

### Auto-scroll
- **Smooth scroll** to bottom
- Triggered on new message
- Duration: 400ms

## 📐 Layout Structure

### Desktop View (> 768px)
```
┌────────────────────────────────────────────┐
│              HEADER (60px)                  │
├────────────────────────────────────────────┤
│                                             │
│                                             │
│           MESSAGES (flex-grow)              │
│                                             │
│                                             │
├────────────────────────────────────────────┤
│       SUGGESTED QUESTIONS (optional)        │
├────────────────────────────────────────────┤
│          INPUT + SEND (80px)                │
└────────────────────────────────────────────┘
```

### Mobile View (< 768px)
- Single column layout
- Full width messages (85% max)
- Stacked suggested questions
- Responsive padding
- Touch-friendly targets (44px min)

## 🖼️ Screenshot Descriptions

### Screenshot 1: Initial State
**Filename:** `initial-view.png` (to be taken)

**Description:**
- Empty chat with welcome message
- Four suggested questions visible
- Clean, modern interface
- Purple gradient header

**Elements visible:**
- Header: "💬 Personal AI Assistant"
- Subtitle: "Ask me anything about my personal data"
- Welcome message from assistant
- 4 suggestion cards in grid
- Empty input field with placeholder
- Disabled send button

### Screenshot 2: Chat Conversation
**Filename:** `chat-conversation.png` (to be taken)

**Description:**
- Multiple messages exchanged
- User messages on right (purple)
- Assistant messages on left (gray)
- Source tags visible
- Scrollable content

**Elements visible:**
- User: "Tell me about yourself"
- Assistant: Response with profile info
- Source tags: "profile"
- User: "What are your skills?"
- Assistant: Skills list with sources
- Input field with new message

### Screenshot 3: Loading State
**Filename:** `loading-state.png` (to be taken)

**Description:**
- Message sent
- Loading animation visible
- User message at bottom
- Waiting for response

**Elements visible:**
- Previous messages
- User's last message
- Assistant bubble with bouncing dots
- Empty input field (ready for next)

### Screenshot 4: Error State
**Filename:** `error-state.png` (to be taken)

**Description:**
- Error message displayed
- Red error banner
- Clear error text
- Retry capability

**Elements visible:**
- Error banner: "Failed to get response..."
- Assistant error message
- Input field still active

### Screenshot 5: Mobile View
**Filename:** `mobile-view.png` (to be taken)

**Description:**
- Responsive layout
- Full-width messages
- Touch-friendly buttons
- Compact header

**Elements visible:**
- Scaled-down header
- Stacked messages
- Single-column suggestions
- Mobile-optimized input

## 🎬 User Flow Diagrams

### First Visit Flow
```
Landing Page
    ↓
See Welcome Message
    ↓
Read Suggested Questions
    ↓
Click or Type Question
    ↓
See Loading Animation
    ↓
Receive Response
    ↓
Continue Conversation
```

### Data Addition Flow
```
User visits API Docs
    ↓
Adds Personal Data
    ↓
Data Saved to DB
    ↓
Embeddings Created
    ↓
Index Updated
    ↓
Chat Now Has Context
```

## 🎨 CSS Highlights

### Gradient Button
```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
box-shadow: 0 2px 8px rgba(102, 126, 234, 0.3);
```

### Message Animations
```css
@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
```

### Loading Dots
```css
@keyframes bounce {
  0%, 80%, 100% {
    transform: scale(0);
  }
  40% {
    transform: scale(1);
  }
}
```

### Hover Effects
```css
.suggestion-button:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(102, 126, 234, 0.2);
}
```

## 📱 Responsive Breakpoints

### Desktop (>1200px)
- Max content width: 1200px
- Message max-width: 70%
- 3-4 columns for suggestions

### Tablet (768px - 1200px)
- Full width with padding
- Message max-width: 75%
- 2 columns for suggestions

### Mobile (<768px)
- Full width, minimal padding
- Message max-width: 85%
- 1 column for suggestions
- Larger touch targets

## 🎯 UX Considerations

### Accessibility
- **Semantic HTML**: Proper heading hierarchy
- **Color Contrast**: WCAG AA compliant
- **Keyboard Navigation**: All interactive elements
- **Focus Indicators**: Visible focus states
- **Screen Readers**: ARIA labels where needed

### Performance
- **Lazy Loading**: Messages load as needed
- **Optimized Images**: (if added later)
- **Debounced Input**: Prevents rapid API calls
- **Virtual Scrolling**: (for many messages)

### User Feedback
- **Loading States**: Clear waiting indicators
- **Error Messages**: Helpful, actionable
- **Success Feedback**: Subtle, non-intrusive
- **Empty States**: Guided suggestions

## 🔄 Interaction Patterns

### Input Behavior
- **Enter**: Send message
- **Shift+Enter**: New line (if multiline enabled)
- **Empty input**: Disabled send button
- **After send**: Clear input, focus maintained

### Scroll Behavior
- **New message**: Auto-scroll to bottom
- **User scrolling**: Don't interrupt
- **Bottom threshold**: Smart scroll detection

### Button States
- **Default**: Normal appearance
- **Hover**: Scale + shadow effect
- **Active**: Slight press effect
- **Disabled**: Grayed out, no pointer

## 🎨 Design Principles

1. **Clean & Modern**: Minimal clutter, focus on content
2. **Conversational**: Chat-like, familiar interface
3. **Responsive**: Works on all devices
4. **Accessible**: Usable by everyone
5. **Fast**: Instant feedback, smooth animations
6. **Clear**: Obvious actions and states

## 📝 Typography

- **Font Family**: System fonts (`-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto'...`)
- **Header**: 24px, bold (600)
- **Subtitle**: 14px, normal
- **Messages**: 15px, normal
- **Timestamps**: 11px, light
- **Source Tags**: 11px, semi-bold (600)

## 🎨 Icon Usage

Currently using SVG icons for:
- **Send Button**: Arrow/send icon
- Future additions could include:
  - Attachment icon
  - Emoji picker icon
  - Settings icon
  - Copy icon
  - Refresh icon

---

**Note:** To capture actual screenshots:
1. Start both backend and frontend
2. Add sample data using `populate_data.py`
3. Interact with the chat interface
4. Use browser dev tools to capture at different breakpoints
5. Save screenshots in a `docs/images/` directory
