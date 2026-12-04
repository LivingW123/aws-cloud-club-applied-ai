import type { Answer } from '@/types/chat';

// Backend URL. On a phone with Expo Go, use your computer's LAN IP instead of localhost.
const API_URL = process.env.EXPO_PUBLIC_API_URL ?? 'http://localhost:8000';

// TODO: switch to streaming with expo/fetch once /chat streams.
export async function sendMessage(message: string, conversationId?: string): Promise<Answer> {
  const res = await fetch(`${API_URL}/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message, conversation_id: conversationId }),
  });
  if (!res.ok) throw new Error(`Chat request failed: ${res.status}`);
  return res.json();
}
