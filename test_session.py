import asyncio,sys
from pathlib import Path
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client

async def check():
    params=StdioServerParameters(command=sys.executable,args=[str(Path(__file__).with_name("server.py").resolve())])
    async with stdio_client(params) as (reader,writer), ClientSession(reader,writer) as client:
        await client.initialize()
        assert {t.name for t in (await client.list_tools()).tools}=={'list_cases','open_case','reveal_record','review_decisions'}
        async def call(name,**kw):
            response=await client.call_tool(name,kw)
            assert not response.isError, response.content
            return response.structuredContent
        cases=await call("list_cases")
        assert len(cases.get('result',[]))==3, cases
        for key,a,b in [('access',2,2),('invoice',3,1),('archive',1,3)]:
            data=await call("open_case",case_id=key)
            assert len(data["events"])==3 and 'reason' not in data
            new=await call("reveal_record",case_id=key,first_choice=a)
            assert new['new_record']['evidence']=='E4'
            for choice in range(1,4):
                result=await call("review_decisions",case_id=key,first_choice=a,final_choice=choice)
                assert result['initial_match'] and result['final_match']==(choice==b)
        assert (await client.call_tool('open_case',{'case_id':'missing'})).isError
        for n in (0,4):
            assert (await client.call_tool('reveal_record',{'case_id':'access','first_choice':n})).isError
        print('Passed: protocol, tool discovery, three cases, nine final decisions and invalid inputs.')

if __name__=='__main__':
    asyncio.run(check())
