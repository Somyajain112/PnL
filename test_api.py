from deribit_api_wrapper import DeribitApiWrapper
import asyncio

config = {
    "deribit": {
        "client_id": "2_umNGT",
        "client_secret": "0LBKE8Dx9GOp3K-rfYnQ--m1ekrlt54ZEBNUyBNKfo",
        "client_url": "wss://test.deribit.com/ws/api/v2"
    }
}

async def test():
    wrapper = DeribitApiWrapper(config)
    resp = await wrapper.get_account_summary()
    print(resp)

asyncio.run(test())
