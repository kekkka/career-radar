"""Owner-facing Telegram command interface."""
from radar_quality import daily_message

def command_keyboard():
    return {'keyboard':[[{'text':'/start'},{'text':'/status'}]],'resize_keyboard':True,'is_persistent':True}

def command_reply(command, history, avito=None):
    if command=='/start':
        return ('Солнышко, запускаю внеплановый поиск по всем 8 работодателям! 💗\n'
                'Пришлю новые подходящие вакансии и итоговый отчёт. Уже отправленные вакансии не дублирую.')
    if command=='/status':
        d=dict(history.get('diagnostics',{}))
        d.setdefault('day','ещё не сформирован')
        for key in ('runs','sent','duplicates','retries'): d.setdefault(key,0)
        if avito: d['avito']=avito
        if d['day']=='ещё не сформирован':
            return 'Career Radar 💗\nПоследний отчёт: ещё не сформирован.\nЦелевой интервал: 30 минут; фактический запуск зависит от GitHub Actions.'
        return daily_message(d)+'\n\nЦелевой интервал: 30 минут; фактический запуск зависит от GitHub Actions.'
    return ('Career Radar 💗\n/start — внеплановый поиск.\n/status — единый отчёт.\n'
            'Команды обрабатываются при ближайшей проверке Telegram.')
