import 'package:flutter/material.dart';
import '../theme.dart';
import '../services/api_service.dart';
import '../services/session.dart';

class LoginScreen extends StatefulWidget {
  const LoginScreen({super.key});

  @override
  State<LoginScreen> createState() => _LoginScreenState();
}

class _LoginScreenState extends State<LoginScreen> {
  final emailController = TextEditingController(text: 'parent@lakeview.school');
  final passwordController = TextEditingController(text: 'secret123');
  bool loading = false;

  Future<void> _login() async {
    final email = emailController.text.trim();
    final password = passwordController.text.trim();
    if (email.isEmpty || password.isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Please fill in both fields.')));
      return;
    }

    setState(() => loading = true);
    final api = ApiService();
    final result = await api.loginParent(email, password);
    setState(() => loading = false);
    if (result != null) {
      Session.setParent(result);
      await Session.save();
      if (!mounted) return;
      Navigator.pushReplacementNamed(context, '/home');
    } else {
      if (!mounted) return;
      ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Login failed. Check your credentials or register.')));
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(24),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              IconButton(onPressed: () => Navigator.pop(context), icon: const Icon(Icons.arrow_back_ios_new_rounded)),
              const SizedBox(height: 16),
              const Text('Welcome back', style: TextStyle(fontSize: 32, fontWeight: FontWeight.w900, color: skoloNavy)),
              const SizedBox(height: 8),
              const Text('Sign in to view your school updates.', style: TextStyle(color: Colors.black54, fontSize: 16)),
              const SizedBox(height: 28),
              TextField(controller: emailController, keyboardType: TextInputType.emailAddress, decoration: const InputDecoration(labelText: 'Email')),
              const SizedBox(height: 16),
              TextField(controller: passwordController, obscureText: true, decoration: const InputDecoration(labelText: 'Password')),
              const SizedBox(height: 24),
              FilledButton(
                onPressed: loading ? null : _login,
                style: FilledButton.styleFrom(minimumSize: const Size.fromHeight(56), backgroundColor: skoloBlue),
                child: Text(loading ? 'Signing in...' : 'Login'),
              ),
              const SizedBox(height: 18),
              Center(
                child: TextButton(
                  onPressed: () => Navigator.pushNamed(context, '/register'),
                  child: const Text('Create an account'),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
