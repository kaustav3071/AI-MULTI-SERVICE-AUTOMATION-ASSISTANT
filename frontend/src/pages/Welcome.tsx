import { Link } from 'react-router-dom';
import { Zap, ArrowRight, CheckCircle, Sparkles, LogOut, User } from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import { useNavigate } from 'react-router-dom';
import { useState } from 'react';
import Footer from '../components/Footer';

const Welcome = () => {
    const { isAuthenticated, user, logout } = useAuth();
    const navigate = useNavigate();

    const handleLogout = () => {
        logout();
        navigate('/');
    };

    return (
        <div className="min-h-screen bg-gray-50">
            {/* Navigation */}
            <nav className="bg-white border-b border-gray-200">
                <div className="max-w-7xl mx-auto px-6 py-4">
                    <div className="flex items-center justify-between">
                        <Link to="/" className="flex items-center space-x-2">
                            <div className="w-10 h-10 bg-indigo-600 rounded-lg flex items-center justify-center">
                                <Zap className="w-6 h-6 text-white" />
                            </div>
                            <span className="text-2xl font-semibold text-gray-900">AI Assistant</span>
                        </Link>

                        <div className="flex items-center space-x-4">
                            {isAuthenticated ? (
                                <div className="flex items-center space-x-4">
                                    <div className="flex items-center space-x-3 px-4 py-2 rounded-lg bg-gray-100">
                                        <User className="w-5 h-5 text-indigo-600" />
                                        <div>
                                            <p className="text-sm font-medium text-gray-900">{user?.name}</p>
                                            <p className="text-xs text-gray-600">{user?.email}</p>
                                        </div>
                                    </div>
                                    <Link
                                        to="/chat"
                                        className="btn-primary"
                                    >
                                        Go to Chat
                                    </Link>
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
                            ) : (
                                <>
                                    <Link to="/login" className="btn-secondary">
                                        Sign In
                                    </Link>
                                    <Link to="/register" className="btn-primary">
                                        Get Started
                                    </Link>
                                </>
                            )}
                        </div>
                    </div>
                </div>
            </nav>

            {/* Hero Section */}
            <div className="max-w-7xl mx-auto px-6 py-20">
                <div className="text-center">
                    <div className="inline-flex items-center justify-center w-20 h-20 rounded-full bg-indigo-100 mb-8">
                        <Sparkles className="w-10 h-10 text-indigo-600" />
                    </div>
                    <h1 className="text-5xl font-bold text-gray-900 mb-6">
                        AI Multi-Service Automation
                    </h1>
                    <p className="text-xl text-gray-600 mb-12 max-w-2xl mx-auto">
                        Your intelligent assistant for train bookings, calculations, PDF analysis, and more.
                        Experience the power of AI-driven automation.
                    </p>

                    {isAuthenticated ? (
                        <Link
                            to="/chat"
                            className="inline-flex items-center px-8 py-4 bg-indigo-600 text-white font-semibold rounded-lg hover:bg-indigo-700 transition-colors space-x-2"
                        >
                            <span>Continue to Chat</span>
                            <ArrowRight className="w-5 h-5" />
                        </Link>
                    ) : (
                        <div className="flex items-center justify-center space-x-4">
                            <Link
                                to="/register"
                                className="inline-flex items-center px-8 py-4 bg-indigo-600 text-white font-semibold rounded-lg hover:bg-indigo-700 transition-colors space-x-2"
                            >
                                <span>Get Started</span>
                                <ArrowRight className="w-5 h-5" />
                            </Link>
                            <Link
                                to="/login"
                                className="inline-flex items-center px-8 py-4 border-2 border-gray-300 text-gray-700 font-semibold rounded-lg hover:border-indigo-600 hover:text-indigo-600 transition-colors"
                            >
                                Sign In
                            </Link>
                        </div>
                    )}
                </div>

                {/* Features Grid */}
                <div className="grid md:grid-cols-3 gap-8 mt-20">
                    <div className="card p-6">
                        <div className="w-12 h-12 bg-indigo-100 rounded-lg flex items-center justify-center mb-4">
                            <CheckCircle className="w-6 h-6 text-indigo-600" />
                        </div>
                        <h3 className="text-xl font-semibold text-gray-900 mb-2">Train Search</h3>
                        <p className="text-gray-600">
                            Find trains, compare prices, and get schedules between any two cities instantly.
                        </p>
                    </div>

                    <div className="card p-6">
                        <div className="w-12 h-12 bg-indigo-100 rounded-lg flex items-center justify-center mb-4">
                            <CheckCircle className="w-6 h-6 text-indigo-600" />
                        </div>
                        <h3 className="text-xl font-semibold text-gray-900 mb-2">Smart Calculations</h3>
                        <p className="text-gray-600">
                            Perform complex calculations with natural language. Just ask and get instant results.
                        </p>
                    </div>

                    <div className="card p-6">
                        <div className="w-12 h-12 bg-indigo-100 rounded-lg flex items-center justify-center mb-4">
                            <CheckCircle className="w-6 h-6 text-indigo-600" />
                        </div>
                        <h3 className="text-xl font-semibold text-gray-900 mb-2">PDF Analysis</h3>
                        <p className="text-gray-600">
                            Upload PDFs and get AI-powered summaries and insights. Ask questions about your documents.
                        </p>
                    </div>
                </div>

                {/* Contact Us Section */}
                <div className="max-w-3xl mx-auto px-6 py-16">
                    <div className="text-center mb-8">
                        <h2 className="text-3xl font-bold text-gray-900 mb-3">Contact Us</h2>
                        <p className="text-gray-600">Have questions? We'd love to hear from you.</p>
                    </div>

                    <ContactForm />
                </div>

                <Footer />
            </div>
        </div>
    );
};

const ContactForm = () => {
    const [formData, setFormData] = useState({
        name: '',
        email: '',
        message: ''
    });
    const [status, setStatus] = useState({ type: '', message: '' });
    const [loading, setLoading] = useState(false);

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        setStatus({ type: '', message: '' });
        setLoading(true);

        try {
            const response = await fetch((import.meta.env.VITE_API_URL || 'http://localhost:5000') + '/contact', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(formData),
            });

            const data = await response.json();

            if (response.ok) {
                setStatus({ type: 'success', message: data.message });
                setFormData({ name: '', email: '', message: '' });
            } else {
                setStatus({ type: 'error', message: data.error || 'Failed to send message' });
            }
        } catch (error) {
            setStatus({ type: 'error', message: 'Network error. Please try again.' });
        } finally {
            setLoading(false);
        }
    };

    return (
        <form onSubmit={handleSubmit} className="card p-8">
            {status.message && (
                <div className={`mb-6 p-4 rounded-lg ${status.type === 'success'
                    ? 'bg-green-50 text-green-700 border border-green-200'
                    : 'bg-red-50 text-red-700 border border-red-200'
                    }`}>
                    {status.message}
                </div>
            )}

            <div className="space-y-4">
                <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">Name</label>
                    <input
                        type="text"
                        required
                        value={formData.name}
                        onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                        className="input-field"
                        placeholder="Your name"
                    />
                </div>

                <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">Email</label>
                    <input
                        type="email"
                        required
                        value={formData.email}
                        onChange={(e) => setFormData({ ...formData, email: e.target.value })}
                        className="input-field"
                        placeholder="your@email.com"
                    />
                </div>

                <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">Message</label>
                    <textarea
                        required
                        value={formData.message}
                        onChange={(e) => setFormData({ ...formData, message: e.target.value })}
                        className="input-field resize-none"
                        rows={5}
                        placeholder="Your message..."
                    />
                </div>

                <button
                    type="submit"
                    disabled={loading}
                    className="btn-primary w-full disabled:opacity-50"
                >
                    {loading ? 'Sending...' : 'Send Message'}
                </button>
            </div>
        </form>
    );
};

export default Welcome;
