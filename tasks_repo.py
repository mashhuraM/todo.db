async def add_task(conn, title, description=None, priority=2):
    task_id = await conn.fetchval(
        '''
        INSERT INTO tasks (title, description, priority)
        VALUES ($1, $2, $3)
        RETURNING id
        ''',
        title, description, priority
    )
    return task_id

async def get_all_tasks(conn):
    tasks = await conn.fetch(
        '''
        SELECT * FROM tasks
        ORDER BY is_done ASC, priority ASC, id ASC
        '''
    )
    return tasks

async def get_tasks_by_status(conn,is_done):
    tasks=await conn.fetch(
        ''' 
       SELECT * FROM tasks
       WHERE is_done=$1
     ''',is_done
    )
    return tasks

async def get_task(conn, task_id):
    tasks=await conn.fetchrow(
        '''SELECT * FROM tasks
           WHERE id=$1''',task_id
    )
    return tasks

async def update_title(conn,task_id,new_title):
    tasks=await conn.execute(
        '''UPDATE tasks
           SET title=$1
           WHERE id=$2''',new_title,task_id
    )
    return tasks=='UPDATE 1'

async def mark_done(conn,task_id):
    tasks=await conn.execute(
        '''
        UPDATE tasks
        SET is_done=$1
        WHERE id=$2''',True,task_id
    )
    return tasks=='UPDATE 1'

async def delete_task(conn,task_id):
    tasks=await conn.execute(
        '''DELETE FROM tasks
        WHERE id=$1''',task_id
    )
    return tasks=='DELETE 1'