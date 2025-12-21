import { useState, useEffect, useRef } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { Send, LogOut, FileText, Upload, X } from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import { chatAPI } from '../services/api';

interface Message {
    role: 'user' | 'assistant';
    content: string;
    id: string;
}

const Chat = () => {
    const [messages, setMessages] = useState<Message[]>([]);
    const [input, setInput] = useState('');
    const [loading, setLoading] = useState(false);
    const [selectedFile, setSelectedFile] = useState<File | null>(null);
    const fileInputRef = useRef<HTMLInputElement>(null);
    const messagesEndRef = useRef<HTMLDivElement>(null);

    const { user, logout } = useAuth();
    const navigate = useNavigate();

    const scrollToBottom = () => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    };

    useEffect(() => {
        scrollToBottom();
    }, [messages]);

    const handleFileSelect = (e: React.ChangeEvent<HTMLInputElement>) => {
        const file = e.target.files?.[0];
        if (file && file.type === 'application/pdf') {
            setSelectedFile(file);
        } else {
            alert('Please select a valid PDF file');
        }
    };

    const handlePDFUpload = async () => {
        if (!selectedFile) return;

        setLoading(true);
        const userMessage: Message = {
            role: 'user',
            content: `📎 Uploaded: ${selectedFile.name}`,
            id: Date.now().toString(),
        };
        setMessages((prev) => [...prev, userMessage]);

        try {
            const response = await chatAPI.uploadPDF(selectedFile);

            const assistantMessage: Message = {
                role: 'assistant',
                content: response.assistant,
                id: (Date.now() + 1).toString(),
            };

            setMessages((prev) => [...prev, assistantMessage]);
            setSelectedFile(null);
            if (fileInputRef.current) {
                fileInputRef.current.value = '';
            }
        } catch (error: any) {
            const errorMessage: Message = {
                role: 'assistant',
                content: error.response?.data?.error || 'Sorry, I couldn\'t process the PDF. Please try again.',
                id: (Date.now() + 1).toString(),
            };
            setMessages((prev) => [...prev, errorMessage]);
        } finally {
            setLoading(false);
        }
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
            const response = await chatAPI.sendMessage(input);

            const assistantMessage: Message = {
                role: 'assistant',
                content: response.assistant,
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

    const handleLogout = () => {
        logout();
        navigate('/');
    };

    return (
        <div className="h-screen flex flex-col bg-gray-50">
            {/* Header */}
            <nav className="bg-white border-b border-gray-200">
                <div className="max-w-7xl mx-auto px-6 py-4">
                    <div className="flex items-center justify-between">
                        <Link to="/">
                            <h1 className="text-2xl font-bold text-gray-900">AI Assistant</h1>
                            <p className="text-sm text-gray-600">Chat with your AI agent</p>
                        </Link>

                        <div className="flex items-center space-x-4">
                            <div className="text-right">
                                <p className="text-gray-900 font-medium">{user?.name}</p>
                                <p className="text-gray-600 text-sm">{user?.email}</p>
                            </div>
                            <Link
                                to="/kaustav-ai"
                                className="px-4 py-2 bg-gradient-to-r from-purple-600 to-indigo-600 text-white font-medium rounded-lg hover:from-purple-700 hover:to-indigo-700 transition-all shadow-md hover:shadow-lg"
                            >
                                🤖 Kaustav AI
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
                            <div className="inline-flex items-center justify-center w-20 h-20 rounded-full bg-indigo-100 mb-6">
                                <FileText className="w-10 h-10 text-indigo-600" />
                            </div>
                            <h2 className="text-3xl font-bold text-gray-900 mb-4">Start a Conversation</h2>
                            <p className="text-gray-600 text-lg mb-8">
                                Ask me anything or upload a PDF for AI-powered summarization
                            </p>
                        </div>
                    ) : (
                        <div className="space-y-6">
                            {messages.map((message) => (
                                <div
                                    key={message.id}
                                    className={`flex ${message.role === 'user' ? 'justify-end' : 'justify-start'}`}
                                >
                                    <div
                                        className={`max-w-[70%] rounded-lg p-4 ${message.role === 'user'
                                            ? 'bg-indigo-600 text-white'
                                            : 'bg-white border border-gray-200 text-gray-900'
                                            }`}
                                    >
                                        <p className="whitespace-pre-wrap">{message.content}</p>
                                    </div>
                                </div>
                            ))}

                            {loading && (
                                <div className="flex justify-start">
                                    <div className="bg-white border border-gray-200 rounded-lg px-6 py-3">
                                        <div className="flex space-x-2">
                                            <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0ms' }}></div>
                                            <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '150ms' }}></div>
                                            <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '300ms' }}></div>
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
            <div className="border-t border-gray-200 bg-white">
                <div className="max-w-4xl mx-auto px-6 py-4">
                    {/* PDF Upload Preview */}
                    {selectedFile && (
                        <div className="mb-4 p-3 bg-indigo-50 border border-indigo-200 rounded-lg flex items-center justify-between">
                            <div className="flex items-center space-x-3">
                                <FileText className="w-5 h-5 text-indigo-600" />
                                <div>
                                    <p className="text-sm font-medium text-gray-900">{selectedFile.name}</p>
                                    <p className="text-xs text-gray-600">{(selectedFile.size / 1024).toFixed(2)} KB</p>
                                </div>
                            </div>
                            <div className="flex items-center space-x-2">
                                <button
                                    onClick={handlePDFUpload}
                                    disabled={loading}
                                    className="text-sm px-4 py-1.5 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 disabled:opacity-50"
                                >
                                    Summarize
                                </button>
                                <button
                                    onClick={() => {
                                        setSelectedFile(null);
                                        if (fileInputRef.current) fileInputRef.current.value = '';
                                    }}
                                    className="p-1.5 text-gray-400 hover:text-gray-600"
                                >
                                    <X className="w-4 h-4" />
                                </button>
                            </div>
                        </div>
                    )}

                    <form onSubmit={handleSubmit} className="flex space-x-3">
                        <input
                            type="file"
                            ref={fileInputRef}
                            accept="application/pdf"
                            onChange={handleFileSelect}
                            className="hidden"
                        />
                        <button
                            type="button"
                            onClick={() => fileInputRef.current?.click()}
                            className="p-3 border border-gray-300 rounded-lg text-gray-600 hover:bg-gray-50 transition-colors"
                            disabled={loading}
                        >
                            <Upload className="w-5 h-5" />
                        </button>
                        <input
                            type="text"
                            value={input}
                            onChange={(e) => setInput(e.target.value)}
                            placeholder="Type your message..."
                            className="flex-1 input-field"
                            disabled={loading}
                        />
                        <button
                            type="submit"
                            disabled={loading || !input.trim()}
                            className="btn-primary px-6 disabled:opacity-50 disabled:cursor-not-allowed flex items-center space-x-2"
                        >
                            <span>Send</span>
                            <Send className="w-5 h-5" />
                        </button>
                    </form>

                    <p className="mt-3 text-xs text-gray-500 text-center">
                        💡 Tip: Upload a PDF to get an AI-powered summary
                    </p>
                </div>
            </div>
        </div>
    );
};

export default Chat;
