## terminal portfolio
An interactive terminal-based portfolio built with Python and the Textual framework to create a more engaging, 
developer-focused way for someone to learn about my experience and work.

GitHub: [https://github.com/adinahhh/portfolio-tui](https://github.com/adinahhh/portfolio-tui)

## ssh portfolio server
A custom SSH server built in Go to power secure, terminal-based access to this portfolio.
- Persistent key storage for returning users  
- Rate limiting, connection limits, and session timeouts  
- Persistent host key management to avoid trust warnings  
- Audit logging for authentication and session activity  
- Deployed on AWS EC2 behind an Elastic IP, managed with systemd

GitHub: [https://github.com/adinahhh/portfolio-ssh](https://github.com/adinahhh/portfolio-ssh)

## compiler-integrated SAST engine (in progress)
I am currently designing a compiler-integrated SAST engine for Go to deepen my understanding of static analysis and 
secure software development.

I originally considered building a custom compiler with SAST scanning built in, but decided to narrow the scope by 
exploring how static analysis could be layered into the existing Go toolchain in a more practical way.

This project has pushed me to think more critically about where pattern-based AST analysis falls short, especially when 
compared with approaches like SSA that can support deeper reasoning about program behavior.

You can view all my projects on my GitHub profile: [https://github.com/adinahhh](https://github.com/adinahhh)
