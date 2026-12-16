from django.apps import AppConfig


class BackendConfig(AppConfig):
    name = 'backend'
    #default_auto_field is used to specify the type of primary key field that will be used for models in this app. By default, Django uses an AutoField, which is an integer that automatically increments. However, if you want to use a different type of primary key field, you can set the default_auto_field attribute to the desired field type.
    #In this case, we are setting default_auto_field to 'django.db.models.BigAutoField', which is a 64-bit integer that can store larger values than the default AutoField. This is useful if you expect to have a large number of records in your models and want to avoid running out of primary key values.
    default_auto_field = 'django.db.models.BigAutoField'
