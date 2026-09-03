import 'package:flutter/material.dart';
import '../services/api_service.dart';
import '../theme.dart';

class RegisterScreen extends StatefulWidget {
  const RegisterScreen({super.key});

  @override
  State<RegisterScreen> createState() => _RegisterScreenState();
}

class _RegisterScreenState extends State<RegisterScreen> {
  final firstNameController = TextEditingController(text: 'Naledi');
  final lastNameController = TextEditingController(text: 'Mokoena');
  final emailController = TextEditingController(text: 'parent@lakeview.school');
  final phoneController = TextEditingController(text: '+27123456789');
  final passwordController = TextEditingController(text: 'secret123');
  final schoolIdController = TextEditingController();
  bool loading = false;
  final api = ApiService();

  Future<void> _register() async {
    if (schoolIdController.text.isEmpty || firstNameController.text.isEmpty || lastNameController.text.isEmpty || emailController.text.isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Please complete the required fields.')));
      return;
    }

    final payload = {
      'school_id': schoolIdController.text.trim(),
      'first_name': firstNameController.text.trim(),
      'last_name': lastNameController.text.trim(),
      'email': emailController.text.trim(),
      'phone': phoneController.text.trim(),
      'is_verified': false,
    };

    setState(() => loading = true);
    final result = await api.registerParent(payload);
    setState(() => loading = false);

    if (!mounted) return;
    if (result != null) {
      ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Registration submitted. Please wait for school approval.')));
      Navigator.pushReplacementNamed(context, '/login');
    } else {
      ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Unable to register right now.')));
    }
  }

  @override
  void initState() {
    super.initState();
    Future.microtask(() async {
      final schools = await api.getSchools();
      if (!mounted || schools.isEmpty) return;
      schoolIdController.text = schools.first['id']?.toString() ?? '';
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(24),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              IconButton(onPressed: () => Navigator.pop(context), icon: const Icon(Icons.arrow_back_ios_new_rounded)),
              const SizedBox(height: 16),
              const Text('Create account', style: TextStyle(fontSize: 32, fontWeight: FontWeight.w900, color: skoloNavy)),
              const SizedBox(height: 8),
              const Text('Register under your school to access community updates.', style: TextStyle(color: Colors.black54, fontSize: 16)),
              const SizedBox(height: 28),
              TextField(controller: firstNameController, decoration: const InputDecoration(labelText: 'First name')),
              const SizedBox(height: 16),
              TextField(controller: lastNameController, decoration: const InputDecoration(labelText: 'Last name')),
              const SizedBox(height: 16),
              TextField(controller: emailController, keyboardType: TextInputType.emailAddress, decoration: const InputDecoration(labelText: 'Email')),
              const SizedBox(height: 16),
              TextField(controller: phoneController, keyboardType: TextInputType.phone, decoration: const InputDecoration(labelText: 'Phone')),
              const SizedBox(height: 16),
              TextField(controller: passwordController, obscureText: true, decoration: const InputDecoration(labelText: 'Password')),
              const SizedBox(height: 16),
              TextField(controller: schoolIdController, decoration: const InputDecoration(labelText: 'School ID')),
              const SizedBox(height: 24),
              FilledButton(
                onPressed: loading ? null : _register,
                style: FilledButton.styleFrom(minimumSize: const Size.fromHeight(56), backgroundColor: skoloBlue),
                child: Text(loading ? 'Registering...' : 'Register'),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
