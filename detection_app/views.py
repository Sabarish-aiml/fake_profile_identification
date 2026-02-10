from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from .models import Detection
from .utils import analyze_profile

def register(request):
    """User registration view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    
    return render(request, 'detection_app/register.html', {'form': form})

def login_view(request):
    """User login view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                return redirect('dashboard')
    else:
        form = AuthenticationForm()
    
    return render(request, 'detection_app/login.html', {'form': form})

def logout_view(request):
    """User logout view"""
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')

@login_required
def dashboard(request):
    """Dashboard/Home page"""
    recent_detections = Detection.objects.filter(user=request.user)[:5]
    total_detections = Detection.objects.filter(user=request.user).count()
    
    context = {
        'recent_detections': recent_detections,
        'total_detections': total_detections,
    }
    return render(request, 'detection_app/dashboard.html', context)

@login_required
def detect(request):
    """Profile detection page with multi-platform support"""
    result_data = None
    
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        multi_platform = request.POST.get('multi_platform', 'on') == 'on'  # Default to multi-platform
        
        if username:
            if multi_platform:
                # Multi-platform detection
                from platform_intelligence.scraper import scrape_all_platforms
                from platform_intelligence.analyzer import analyze_cross_platform
                from platform_intelligence.models import PlatformDetection
                
                # Scrape all platforms
                platform_results = scrape_all_platforms(username)
                
                # Analyze cross-platform
                analysis = analyze_cross_platform(platform_results)
                
                # Save main detection record
                detection = Detection.objects.create(
                    user=request.user,
                    username=username,
                    result=analysis['overall_verdict'].lower(),
                    confidence=analysis['overall_risk_score'],
                    is_multi_platform=True,
                    overall_risk_score=analysis['overall_risk_score'],
                    platform_data=analysis
                )
                
                # Save per-platform results
                for platform_result in analysis['platforms']:
                    PlatformDetection.objects.create(
                        detection=detection,
                        platform_name=platform_result['platform'],
                        username_variant=platform_result.get('username_variant'),
                        found=platform_result['found'],
                        risk_score=platform_result['risk_score'],
                        label=platform_result['label'],
                        metadata=platform_result.get('profile_data') or {}
                    )
                
                result_data = {
                    'username': username,
                    'is_multi_platform': True,
                    'overall_verdict': analysis['overall_verdict'],
                    'overall_risk_score': analysis['overall_risk_score'],
                    'platforms': analysis['platforms'],
                    'platforms_found': analysis['platforms_found'],
                    'total_platforms': analysis['total_platforms'],
                }
            else:
                # Single username detection (legacy)
                result, confidence = analyze_profile(username)
                
                detection = Detection.objects.create(
                    user=request.user,
                    username=username,
                    result=result,
                    confidence=confidence,
                    is_multi_platform=False
                )
                
                result_data = {
                    'username': username,
                    'is_multi_platform': False,
                    'result': result,
                    'confidence': confidence,
                    'color': 'success' if result == 'genuine' else 'danger'
                }
    
    return render(request, 'detection_app/detect.html', {'result': result_data})

@login_required
def history(request):
    """Detection history page"""
    detections = Detection.objects.filter(user=request.user)
    
    context = {
        'detections': detections,
    }
    return render(request, 'detection_app/history.html', context)

@login_required
def about(request):
    """About page"""
    return render(request, 'detection_app/about.html')
