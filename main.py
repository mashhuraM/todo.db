import asyncio
from db import get_connection,create_tables
from tasks_repo import add_task,get_all_tasks,get_tasks_by_status,get_task,update_title,mark_done,delete_task


async def main():
    async with get_connection() as pool:
        await create_tables(pool)

        while True:
            print('''
            ========= TODO ========
            1.Show all tasks
            2.Show not done tasks
            3.Add a task
            4.Show one task
            5.Change a title
            6.Mark as done
            7.Delete a task
            0.Exit
            ''')
            case=input('Choose: ')
            match case:
                case '1':
                    data=await get_all_tasks(pool)
                    if not data:
                        print('No tasks')
                    for tasks in data:
                        status=f'{'[❌] =' if not tasks['is_done'] else '✅'}'
                        priority='' 
                        if tasks['priority']==1:
                            priority='high'
                        elif tasks['priority']==2:
                            priority='medium'
                        else:
                            priority='low'
                        print(status+' '+tasks['title']+' '+f'({priority})')
                case '2':
                    data=await get_tasks_by_status(pool,False)
                    if not data:
                        print('No tasks')
                    else :
                        for i in data:
                                status =f'[❌]' if not i['is_done'] else '[✅]'
                                if i['priority'] == 1:
                                 priority = 'high'
                                elif i['priority'] == 2:
                                  priority = 'medium'
                                else:
                                    priority = 'low'

                                print(f"{status} {i['id']}. {i['title']} ({priority})")
                case '3':
                    title=input('Enter tasks title: ')
                    description=input('Enter tasks description: ')
                    priority=int(input('Enter tasks priority from 1 to 3: '))

                    response=await add_task(pool,title,description,priority)
                    print(f'Task added! ID: {response}')

                case '4':
                    task_id=int(input('Enter id for fiding: '))
                    i=await get_task(pool,task_id)
                    if not i:
                        print('No tasks')
                    else:                   
                     print(f'''
                    ID: {i['id']}
                    Title: {i['title']}
                    Description: {i['description']}
                    Created at: {i['created_at'].strftime('%d.%m.%Y %H:%M')}
''')
                case '5':
                    task_id=int(input('Enter id for update: '))
                    new_title=input('Enter new_title: ')
                    i=await update_title(pool,task_id,new_title)        
                    if i:
                        print('Updating successfully!')
                    else:
                        print('Task not found')       
                case '6':
                    task_id=int(input('Enter id for update: '))
                    i=await mark_done(pool,task_id)
                    if i:
                        print('Task marked as done')
                    else:
                        print('Task not found')
                case '7':
                    task_id=int(input('Enter task id for deleting: '))
                    i=await delete_task(pool,task_id)
                    if i:
                        print('Task deleted successfully!')
                    else:
                        print('Task not found')

                case '0':
                    choice=input('Are you sure to exit? (yes/no): ')
                    if choice.lower()=='yes':
                        print('===== LogOut successfully! =====')
                        break
                    print('Returning to the crud....')

asyncio.run(main())