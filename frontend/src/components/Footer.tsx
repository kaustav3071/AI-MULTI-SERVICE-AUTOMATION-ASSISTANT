import { Github, Mail, ExternalLink } from 'lucide-react';

const Footer = () => {
    return (
        <footer className="bg-white border-t border-gray-200">
            <div className="max-w-7xl mx-auto px-6 py-6">
                {/* Single Row Layout */}
                <div className="flex flex-col md:flex-row justify-between items-center gap-4">
                    {/* Left - Developer Info */}
                    <div className="text-center md:text-left">
                        <p className="text-sm text-gray-600">
                            Developed by <span className="font-semibold text-gray-900">Kaustav Das</span>
                        </p>
                        <a
                            href="mailto:kaustavdas2027@gmail.com"
                            className="text-xs text-gray-500 hover:text-indigo-600 transition-colors inline-flex items-center gap-1"
                        >
                            <Mail className="w-3 h-3" />
                            kaustavdas2027@gmail.com
                        </a>
                    </div>

                    {/* Right - Links */}
                    <div className="flex items-center gap-4">
                        <a
                            href="https://github.com/kaustav3071"
                            target="_blank"
                            rel="noopener noreferrer"
                            className="text-gray-600 hover:text-gray-900 transition-colors"
                            title="GitHub"
                        >
                            <Github className="w-5 h-5" />
                        </a>
                        <a
                            href="https://kaustav-das.vercel.app/"
                            target="_blank"
                            rel="noopener noreferrer"
                            className="text-gray-600 hover:text-gray-900 transition-colors"
                            title="Portfolio"
                        >
                            <ExternalLink className="w-5 h-5" />
                        </a>
                        <p className="text-xs text-gray-500 ml-4">
                            © {new Date().getFullYear()} All rights reserved
                        </p>
                    </div>
                </div>
            </div>
        </footer>
    );
};

export default Footer;
