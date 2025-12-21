import { useState, useEffect, useRef } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { Send, LogOut, Sparkles, Trash2 } from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import axios from 'axios';

interface Message {
    role: 'user' | 'assistant';
    content: string;
    id: string;
}

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000';

const KaustavChat = () => {
    const [messages, setMessages] = useState<Message[]>([]);
    const [input, setInput] = useState('');
    const [loading, setLoading] = useState(false);
    const messagesEndRef = useRef<HTMLDivElement>(null);

    const { user, logout } = useAuth();
    const navigate = useNavigate();

    const scrollToBottom = () => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    };

    useEffect(() => {
        scrollToBottom();
    }, [messages]);

    const exampleQuestions = [
        "Who is Kaustav?",
        "What is your education background?",
        "Tell me about your skills",
        "What projects have you worked on?",
        "What are your contact details?"
    ];

    const handleExampleClick = (question: string) => {
        setInput(question);
    };

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        if (!input.trim() || loading) return;

        const userMessage: Message = {
            role: 'user',
            content: input,
            id: Date.now().toString(),
        };

        setMessages((prev) => [...prev, userMessage]);
        setInput('');
        setLoading(true);

        try {
            const token = localStorage.getItem('token');
            const response = await axios.post(
                `${API_URL}/kaustav-ai/chat`,
                { message: input },
                {
                    headers: {
                        'Authorization': `Bearer ${token}`,
                        'Content-Type': 'application/json'
                    }
                }
            );

            const assistantMessage: Message = {
                role: 'assistant',
                content: response.data.assistant,
                id: (Date.now() + 1).toString(),
            };

            setMessages((prev) => [...prev, assistantMessage]);
        } catch (error: any) {
            const errorMessage: Message = {
                role: 'assistant',
                content: error.response?.data?.error || 'Sorry, I encountered an error. Please try again.',
                id: (Date.now() + 1).toString(),
            };
            setMessages((prev) => [...prev, errorMessage]);
        } finally {
            setLoading(false);
        }
    };

    const handleClearHistory = async () => {
        if (!confirm('Are you sure you want to clear the chat history?')) return;

        try {
            const token = localStorage.getItem('token');
            await axios.post(
                `${API_URL}/kaustav-ai/clear-history`,
                {},
                {
                    headers: {
                        'Authorization': `Bearer ${token}`
                    }
                }
            );
            setMessages([]);
        } catch (error) {
            console.error('Failed to clear history:', error);
        }
    };

    const handleLogout = () => {
        logout();
        navigate('/');
    };

    return (
        <div className="h-screen flex flex-col bg-gradient-to-br from-purple-50 via-violet-50 to-indigo-50">
            {/* Header */}
            <nav className="bg-white/80 backdrop-blur-md border-b border-violet-200 shadow-sm">
                <div className="max-w-7xl mx-auto px-6 py-4">
                    <div className="flex items-center justify-between">
                        <Link to="/">
                            <div className="flex items-center space-x-3">
                                <div className="w-10 h-10 rounded-full bg-gradient-to-br from-purple-600 to-violet-600 flex items-center justify-center">
                                    <Sparkles className="w-6 h-6 text-white" />
                                </div>
                                <div>
                                    <h1 className="text-2xl font-bold bg-gradient-to-r from-purple-600 to-violet-600 bg-clip-text text-transparent">
                                        Kaustav AI
                                    </h1>
                                    <p className="text-sm text-gray-600">Your personal AI about Kaustav Das</p>
                                </div>
                            </div>
                        </Link>

                        <div className="flex items-center space-x-4">
                            <button
                                onClick={handleClearHistory}
                                className="px-4 py-2 border border-violet-300 text-violet-700 rounded-lg hover:bg-violet-50 transition-colors flex items-center space-x-2"
                                disabled={messages.length === 0}
                            >
                                <Trash2 className="w-4 h-4" />
                                <span>Clear</span>
                            </button>
                            <div className="text-right">
                                <p className="text-gray-900 font-medium">{user?.name}</p>
                                <p className="text-gray-600 text-sm">{user?.email}</p>
                            </div>
                            <Link
                                to="/chat"
                                className="px-4 py-2 bg-indigo-600 text-white font-medium rounded-lg hover:bg-indigo-700 transition-colors"
                            >
                                Back to Chat
                            </Link>
                            <button
                                onClick={handleLogout}
                                className="btn-secondary flex items-center space-x-2"
                            >
                                <LogOut className="w-4 h-4" />
                                <span>Logout</span>
                            </button>
                        </div>
                    </div>
                </div>
            </nav>

            {/* Messages Area */}
            <div className="flex-1 overflow-y-auto px-6 py-8">
                <div className="max-w-4xl mx-auto">
                    {messages.length === 0 ? (
                        <div className="text-center py-20">
                            <div className="inline-flex items-center justify-center w-24 h-24 rounded-full bg-gradient-to-br from-purple-100 to-violet-100 mb-6">
                                <Sparkles className="w-12 h-12 text-purple-600" />
                            </div>
                            <h2 className="text-3xl font-bold bg-gradient-to-r from-purple-600 to-violet-600 bg-clip-text text-transparent mb-4">
                                Ask Me About Kaustav!
                            </h2>
                            <p className="text-gray-600 text-lg mb-8">
                                I'm a specialized AI trained on information about Kaustav Das.<br />
                                I can answer questions about his education, skills, projects, and more!
                            </p>

                            {/* Example Questions */}
                            <div className="max-w-2xl mx-auto">
                                <p className="text-sm text-gray-500 mb-4 font-medium">Try asking:</p>
                                <div className="flex flex-wrap gap-3 justify-center">
                                    {exampleQuestions.map((question, idx) => (
                                        <button
                                            key={idx}
                                            onClick={() => handleExampleClick(question)}
                                            className="px-4 py-2 bg-white border-2 border-violet-200 text-violet-700 rounded-full hover:border-violet-400 hover:shadow-md transition-all text-sm font-medium"
                                        >
                                            {question}
                                        </button>
                                    ))}
                                </div>
                            </div>

                            <div className="mt-8 p-4 bg-amber-50 border border-amber-200 rounded-lg max-w-2xl mx-auto">
                                <p className="text-sm text-amber-800">
                                    ⚠️ <strong>Note:</strong> This AI only answers questions about Kaustav Das.
                                    For general queries, train searches, or calculations, please use the main
                                    <Link to="/chat" className="underline ml-1">chat interface</Link>.
                                </p>
                            </div>
                        </div>
                    ) : (
                        <div className="space-y-6">
                            {messages.map((message) => (
                                <div
                                    key={message.id}
                                    className={`flex ${message.role === 'user' ? 'justify-end' : 'justify-start'}`}
                                >
                                    <div
                                        className={`max-w-[70%] rounded-2xl p-4 ${message.role === 'user'
                                            ? 'bg-gradient-to-br from-purple-600 to-violet-600 text-white shadow-lg'
                                            : 'bg-white border-2 border-violet-100 text-gray-900 shadow-md'
                                            }`}
                                    >
                                        <p className="whitespace-pre-wrap leading-relaxed">{message.content}</p>
                                    </div>
                                </div>
                            ))}

                            {loading && (
                                <div className="flex justify-start">
                                    <div className="bg-white border-2 border-violet-100 rounded-2xl px-6 py-3 shadow-md">
                                        <div className="flex space-x-2">
                                            <div className="w-2 h-2 bg-purple-400 rounded-full animate-bounce" style={{ animationDelay: '0ms' }}></div>
                                            <div className="w-2 h-2 bg-violet-400 rounded-full animate-bounce" style={{ animationDelay: '150ms' }}></div>
                                            <div className="w-2 h-2 bg-purple-400 rounded-full animate-bounce" style={{ animationDelay: '300ms' }}></div>
                                        </div>
                                    </div>
                                </div>
                            )}

                            <div ref={messagesEndRef} />
                        </div>
                    )}
                </div>
            </div>

            {/* Input Area */}
            <div className="border-t border-violet-200 bg-white/80 backdrop-blur-md">
                <div className="max-w-4xl mx-auto px-6 py-4">
                    <form onSubmit={handleSubmit} className="flex space-x-3">
                        <input
                            type="text"
                            value={input}
                            onChange={(e) => setInput(e.target.value)}
                            placeholder="Ask me about Kaustav..."
                            className="flex-1 px-4 py-3 border-2 border-violet-200 rounded-xl focus:outline-none focus:border-violet-400 focus:ring-2 focus:ring-violet-200 transition-all"
                            disabled={loading}
                        />
                        <button
                            type="submit"
                            disabled={loading || !input.trim()}
                            className="px-6 py-3 bg-gradient-to-r from-purple-600 to-violet-600 text-white rounded-xl hover:shadow-lg disabled:opacity-50 disabled:cursor-not-allowed flex items-center space-x-2 transition-all"
                        >
                            <span className="font-medium">Send</span>
                            <Send className="w-5 h-5" />
                        </button>
                    </form>

                    <p className="mt-3 text-xs text-gray-500 text-center">
                        🤖 Powered by RAG (Retrieval Augmented Generation)
                    </p>
                </div>
            </div>
        </div>
    );
};

export default KaustavChat;
