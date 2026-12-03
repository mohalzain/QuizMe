import sessions_states
import asyncio



async def verify_answers(response,request):
    try:
        content_type = request.headers.get("content-type", "")
        print(content_type)
        '''
        if content_type in ['application/x-www-form-urlencoded']:
            print('hit')
            form_data = await request.form()
            
            return {'message':'sucess','question':q,'mcq':m, 'ans':r}
        if  'multipart/form-data' in content_type:
            print('hit')
            form_data = await request.form()
            
            return{'message':'hit','question':q,'mcq':m, 'ans':r}
            '''
        if content_type == 'application/json' :
            json_data =  await request.json()
            print(json_data)
            idx = json_data['question_index']
            user_answer = json_data['answer']
            #print(json_data)
            id = int(request.cookies.get('track-id'))
            print('verifying....')
            print(sessions_states.session[id].questions[idx].correct)
            if sessions_states.session[id].questions[idx].correct == user_answer:
                return {'message':'sucess','data':1}
            else:
                return {'message':'sucess','data':0}
                       
    except:
        print(id)
    return{'message':'failed-outofbound'}