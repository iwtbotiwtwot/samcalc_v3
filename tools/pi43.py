def patch(s):
    start=s.index('    v=job_fold(jobs)\n')
    end=s.index('    data=(s[0]',start)
    s=s[:start]+'''    s,stats=_finish43(jobs,terms,n,a.backend,a.cache_merges)
    print('Merge backend',a.backend,'reused',stats['reused'],'written',stats['written'])
'''+s[end:]
    s=s.replace("    parser.add_argument('--pause-after',type=int)","""    parser.add_argument('--backend',choices=['native','gmp'],default='native')
    parser.add_argument('--cache-merges',action='store_true')
    parser.add_argument('--pause-after',type=int)""")
    s=s.replace('1<=n<=1000000 and 1<=a.workers','1<=n<=(10000000 if a.backend=="gmp" else 1000000) and 1<=a.workers').replace("parser.error('1..1000000 places,","parser.error('1..1000000 native or 10000000 GMP places,")
    s=s.replace('ex.map(job_work,pending','ex.map(_work43 if a.backend=="gmp" else job_work,pending')
    return s.replace("manifest={'places':n,'terms':terms","manifest={'merge_backend':a.backend,'merges':stats,'places':n,'terms':terms")
