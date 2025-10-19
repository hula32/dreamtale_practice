from django.shortcuts import render, redirect
from .models import Story
import openai, os


openai.api_key = os.getenv('OPENAI_API_KEY')


def index(request):
    stories = Story.objects.all().order_by('-id')
    return render(request, 'index.html', {'stories': stories})


def create_story(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author_persona')
        hero = request.POST.get('hero')
        setting = request.POST.get('setting')
        moral = request.POST.get('moral')
        tone = request.POST.get('tone')
        length = int(request.POST.get('length', 5))
        language = request.POST.get('language', 'ko')


        prompt = f"""
        You are a storyteller for children aged 4–8. Language: {language}.
        Write a {length}-chapter fairy tale about {hero} in {setting}.
        Tone: {tone}. Moral: {moral}. Author style: {author}.
        Each chapter should be short and heartwarming.
        Return plain text only.
        """


        response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[
        {"role": "system", "content": "You are a children’s storyteller."},
        {"role": "user", "content": prompt},
        ],
        temperature=0.9
        )


        story_text = response.choices[0].message.content


        story = Story.objects.create(
        title=title, author_persona=author, hero=hero,
        setting=setting, moral=moral, tone=tone, length=length,
        language=language, content=story_text
        )


        return redirect('view_story', story_id=story.id)
    return render(request, 'create.html')


def view_story(request, story_id):
    story = Story.objects.get(id=story_id)
    return render(request, 'view.html', {'story': story})
