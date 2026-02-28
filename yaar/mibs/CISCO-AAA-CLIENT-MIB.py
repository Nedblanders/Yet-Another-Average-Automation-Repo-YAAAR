# SNMP MIB module (CISCO-AAA-CLIENT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-AAA-CLIENT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:04:58 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoAAAClientMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 158)
)
if mibBuilder.loadTexts:
    ciscoAAAClientMIB.setRevisions(
        ("2001-11-19 00:00",
         "2001-05-10 00:00")
    )
if mibBuilder.loadTexts:
    ciscoAAAClientMIB.setLastUpdated("200111190000Z")
if mibBuilder.loadTexts:
    ciscoAAAClientMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAAAClientMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-aaa@cisco.com")
if mibBuilder.loadTexts:
    ciscoAAAClientMIB.setDescription("This MIB module provides data for authentication method priority based on Authentication, Authorization, Accounting (AAA) protocols. References: The TACACS+ Protocol Version 1.78, Internet Draft RFC 1411 Telnet Authentication: Kerberos Version 4. RFC 1964 The Kerberos Version 5 GSS-API Mechanism. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class SessionType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("telnet", 1),
          ("console", 2),
          ("http", 3))
    )

    if mibBuilder.loadTexts:
        description = "Represents a session type. telnet(1) indicates telnet session. console(2) indicates console session. http(3) indicates http session. "


class AuthenMethod(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("tacacs", 1),
          ("radius", 2),
          ("kerberos", 3),
          ("local", 4))
    )

    if mibBuilder.loadTexts:
        description = "Represents authentication method. tacacs(1) indicates that TACACS method is used for authentication. radius(2) indicates that RADIUS method is used for authentication. kerberos(3) indicates that KERBEROS method is used for authentication. local(4) indicates that local password is used for authentication. Which password is used depend on what login mode users specified. "


class LoginMode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("login", 1),
          ("enable", 2))
    )

    if mibBuilder.loadTexts:
        description = "Represents login mode. login(1) indicates the normal mode. enable(2) indicates the privileged mode. "


# MIB Managed Objects in the order of their OIDs

_CacMIBObjects_ObjectIdentity = ObjectIdentity
cacMIBObjects = _CacMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 1)
)
_CacPriority_ObjectIdentity = ObjectIdentity
cacPriority = _CacPriority_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 1, 1)
)
_CacPriorityTable_Object = MibTable
cacPriorityTable = _CacPriorityTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cacPriorityTable.setStatus("current")
if mibBuilder.loadTexts:
    cacPriorityTable.setDescription("This table contains entries for AAA authentication methods configured in the system. At startup, agent set up all the entries of the table. All authentication methods will be disabled except local authentication will be enabled for each session type and login mode. Users later can enable/disable a specific authentication method through cacEnable object. The following table describes the startup state of each authentication method and session type in normal login mode and enable login mode. AuthenMethod Console Session Telnet Session Http Session ------------ ---------------- ---------------- ------------ tacacs disabled disabled disabled radius disabled disabled disabled kerberos disabled disabled disabled local enabled(*) enabled(*) enabled(*) (*) denotes primary method. ")
_CacPriorityEntry_Object = MibTableRow
cacPriorityEntry = _CacPriorityEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 1, 1, 1, 1)
)
cacPriorityEntry.setIndexNames(
    (0, "CISCO-AAA-CLIENT-MIB", "cacSession"),
    (0, "CISCO-AAA-CLIENT-MIB", "cacAuthen"),
    (0, "CISCO-AAA-CLIENT-MIB", "cacLoginMode"),
)
if mibBuilder.loadTexts:
    cacPriorityEntry.setStatus("current")
if mibBuilder.loadTexts:
    cacPriorityEntry.setDescription("An entry containing the priority number of an authentication method used in a session. ")
_CacSession_Type = SessionType
_CacSession_Object = MibTableColumn
cacSession = _CacSession_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 1, 1, 1, 1, 1),
    _CacSession_Type()
)
cacSession.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cacSession.setStatus("current")
if mibBuilder.loadTexts:
    cacSession.setDescription("This is the session type used to connect to the network device. ")
_CacAuthen_Type = AuthenMethod
_CacAuthen_Object = MibTableColumn
cacAuthen = _CacAuthen_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 1, 1, 1, 1, 2),
    _CacAuthen_Type()
)
cacAuthen.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cacAuthen.setStatus("current")
if mibBuilder.loadTexts:
    cacAuthen.setDescription("This is the authentication method used to authenticate users. ")
_CacLoginMode_Type = LoginMode
_CacLoginMode_Object = MibTableColumn
cacLoginMode = _CacLoginMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 1, 1, 1, 1, 3),
    _CacLoginMode_Type()
)
cacLoginMode.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cacLoginMode.setStatus("current")
if mibBuilder.loadTexts:
    cacLoginMode.setDescription("This is the login mode user used to login to the network device. ")
_CacEnable_Type = TruthValue
_CacEnable_Object = MibTableColumn
cacEnable = _CacEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 1, 1, 1, 1, 4),
    _CacEnable_Type()
)
cacEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cacEnable.setStatus("current")
if mibBuilder.loadTexts:
    cacEnable.setDescription("It indicates whether the authentication method denoted by cacAuthen is enabled or not. When this object is true(1), the authentication method denoted by cacAuthen is enabled. When this object is false(2), the authentication method denoted by cacAuthen is disabled. If the value of cacAuthen is local, the value of this object cannot be set to false(2). ")


class _CacPriorityNumber_Type(Integer32):
    """Custom type cacPriorityNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4),
    )


_CacPriorityNumber_Type.__name__ = "Integer32"
_CacPriorityNumber_Object = MibTableColumn
cacPriorityNumber = _CacPriorityNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 1, 1, 1, 1, 5),
    _CacPriorityNumber_Type()
)
cacPriorityNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cacPriorityNumber.setStatus("current")
if mibBuilder.loadTexts:
    cacPriorityNumber.setDescription("This is the priority number of an authentication method to be used in user authentication for a session. This value is automatically assigned and reflects the relative priority of the authentication method denoted by cacAuthen with respected to already configured authentication methods. It is assigned in the order in which the authentication method is enabled by the user through cacEnable. The higher value has the higher priority. This object is used to determine the fallback order in case the primary authentication method indicated by cacPrimaryMethod failed. If the authentication method denoted by cacAuthen is disabled for the type of session denoted by cacSession, the value of this object is equal to 0. ")
_CacPrimaryMethod_Type = TruthValue
_CacPrimaryMethod_Object = MibTableColumn
cacPrimaryMethod = _CacPrimaryMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 1, 1, 1, 1, 6),
    _CacPrimaryMethod_Type()
)
cacPrimaryMethod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cacPrimaryMethod.setStatus("current")
if mibBuilder.loadTexts:
    cacPrimaryMethod.setDescription("It indicates whether the authentication method denoted by cacAuthen is the primary (first one to be tried) method when there are multiple authentication method configured. Setting this object to true(1) will make the authentication method denoted by cacAuthen to be the primary authentication method for the session denoted by cacSession. The previously configured primary method will be changed to false(2). Setting this object to false(2) is not allowed. ")
_CacLoginConfig_ObjectIdentity = ObjectIdentity
cacLoginConfig = _CacLoginConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 1, 2)
)
_CacLoginConfigTable_Object = MibTable
cacLoginConfigTable = _CacLoginConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cacLoginConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cacLoginConfigTable.setDescription("A table that contains login configuration which is associated with this system. ")
_CacLoginConfigEntry_Object = MibTableRow
cacLoginConfigEntry = _CacLoginConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 1, 2, 1, 1)
)
cacLoginConfigEntry.setIndexNames(
    (0, "CISCO-AAA-CLIENT-MIB", "cacLoginMode"),
    (0, "CISCO-AAA-CLIENT-MIB", "cacSession"),
)
if mibBuilder.loadTexts:
    cacLoginConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cacLoginConfigEntry.setDescription("An entry containing the configuration of the login. ")


class _CacMaxLoginAttempt_Type(Integer32):
    """Custom type cacMaxLoginAttempt based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(3, 10),
    )


_CacMaxLoginAttempt_Type.__name__ = "Integer32"
_CacMaxLoginAttempt_Object = MibTableColumn
cacMaxLoginAttempt = _CacMaxLoginAttempt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 1, 2, 1, 1, 1),
    _CacMaxLoginAttempt_Type()
)
cacMaxLoginAttempt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cacMaxLoginAttempt.setStatus("current")
if mibBuilder.loadTexts:
    cacMaxLoginAttempt.setDescription("Indicates the maximum number of login attempts allowed. Setting this variable to 0 will disable the attempt limit checking. If the login session type does not support this attempt limit checking, the value of this object can only be set to 0. ")


class _CacLockoutPeriod_Type(Integer32):
    """Custom type cacLockoutPeriod based on Integer32"""
    defaultValue = 30

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(30, 600),
    )


_CacLockoutPeriod_Type.__name__ = "Integer32"
_CacLockoutPeriod_Object = MibTableColumn
cacLockoutPeriod = _CacLockoutPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 1, 2, 1, 1, 2),
    _CacLockoutPeriod_Type()
)
cacLockoutPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cacLockoutPeriod.setStatus("deprecated")
if mibBuilder.loadTexts:
    cacLockoutPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    cacLockoutPeriod.setDescription("Indicates the lockout period after the maximum number of login attempt is met. For console, the console input will be frozen during this period. For remote logins, the connection will be closed and any subsequent access from that station will be closed during the lockout time. Setting this variable to 0 will disable the lockout. If the login session type does not support this lockout period, the value of this object can only be set to 0. If the lockout period is greater than the maximum value reportable by this object then this object should report its maximum value (600) and cacLockoutPeriodExt must be used to report the lockout period. ")


class _CacLockoutPeriodExt_Type(Integer32):
    """Custom type cacLockoutPeriodExt based on Integer32"""
    defaultValue = 30

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(30, 43200),
    )


_CacLockoutPeriodExt_Type.__name__ = "Integer32"
_CacLockoutPeriodExt_Object = MibTableColumn
cacLockoutPeriodExt = _CacLockoutPeriodExt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 1, 2, 1, 1, 3),
    _CacLockoutPeriodExt_Type()
)
cacLockoutPeriodExt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cacLockoutPeriodExt.setStatus("current")
if mibBuilder.loadTexts:
    cacLockoutPeriodExt.setUnits("seconds")
if mibBuilder.loadTexts:
    cacLockoutPeriodExt.setDescription("Specifies the lockout period after the maximum number of login attempt is met. For console, the console input will be frozen during this period. For remote logins, the connection will be closed and any subsequent access from that station will be closed during the lockout time. Setting this variable to 0 will disable the lockout. If the login session type does not support this lockout period, the value of this object can only be set to 0. ")
_CacMIBNotifications_ObjectIdentity = ObjectIdentity
cacMIBNotifications = _CacMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 2)
)
_CacMIBConformance_ObjectIdentity = ObjectIdentity
cacMIBConformance = _CacMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 3)
)
_CacMIBCompliances_ObjectIdentity = ObjectIdentity
cacMIBCompliances = _CacMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 3, 1)
)
_CacMIBGroups_ObjectIdentity = ObjectIdentity
cacMIBGroups = _CacMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 3, 2)
)

# Managed Objects groups

cacPriorityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 3, 2, 1)
)
cacPriorityGroup.setObjects(
      *(("CISCO-AAA-CLIENT-MIB", "cacEnable"),
        ("CISCO-AAA-CLIENT-MIB", "cacPriorityNumber"),
        ("CISCO-AAA-CLIENT-MIB", "cacPrimaryMethod"))
)
if mibBuilder.loadTexts:
    cacPriorityGroup.setStatus("current")
if mibBuilder.loadTexts:
    cacPriorityGroup.setDescription("A collection of objects providing the AAA client priority information. ")

cacLoginConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 3, 2, 2)
)
cacLoginConfigGroup.setObjects(
      *(("CISCO-AAA-CLIENT-MIB", "cacMaxLoginAttempt"),
        ("CISCO-AAA-CLIENT-MIB", "cacLockoutPeriod"))
)
if mibBuilder.loadTexts:
    cacLoginConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cacLoginConfigGroup.setDescription("A collection of objects providing the AAA client login configuration. ")

cacLoginConfigGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 3, 2, 3)
)
cacLoginConfigGroupRev1.setObjects(
      *(("CISCO-AAA-CLIENT-MIB", "cacMaxLoginAttempt"),
        ("CISCO-AAA-CLIENT-MIB", "cacLockoutPeriodExt"))
)
if mibBuilder.loadTexts:
    cacLoginConfigGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cacLoginConfigGroupRev1.setDescription("A collection of objects providing the AAA client login configuration. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cacMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 3, 1, 1)
)
cacMIBCompliance.setObjects(
      *(("CISCO-AAA-CLIENT-MIB", "cacPriorityGroup"),
        ("CISCO-AAA-CLIENT-MIB", "cacLoginConfigGroup"))
)
if mibBuilder.loadTexts:
    cacMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cacMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO AAA Client MIB")

cacMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 158, 3, 1, 2)
)
cacMIBCompliance2.setObjects(
      *(("CISCO-AAA-CLIENT-MIB", "cacPriorityGroup"),
        ("CISCO-AAA-CLIENT-MIB", "cacLoginConfigGroupRev1"))
)
if mibBuilder.loadTexts:
    cacMIBCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cacMIBCompliance2.setDescription("The compliance statement for entities which implement the CISCO AAA Client MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-AAA-CLIENT-MIB",
    **{"SessionType": SessionType,
       "AuthenMethod": AuthenMethod,
       "LoginMode": LoginMode,
       "ciscoAAAClientMIB": ciscoAAAClientMIB,
       "cacMIBObjects": cacMIBObjects,
       "cacPriority": cacPriority,
       "cacPriorityTable": cacPriorityTable,
       "cacPriorityEntry": cacPriorityEntry,
       "cacSession": cacSession,
       "cacAuthen": cacAuthen,
       "cacLoginMode": cacLoginMode,
       "cacEnable": cacEnable,
       "cacPriorityNumber": cacPriorityNumber,
       "cacPrimaryMethod": cacPrimaryMethod,
       "cacLoginConfig": cacLoginConfig,
       "cacLoginConfigTable": cacLoginConfigTable,
       "cacLoginConfigEntry": cacLoginConfigEntry,
       "cacMaxLoginAttempt": cacMaxLoginAttempt,
       "cacLockoutPeriod": cacLockoutPeriod,
       "cacLockoutPeriodExt": cacLockoutPeriodExt,
       "cacMIBNotifications": cacMIBNotifications,
       "cacMIBConformance": cacMIBConformance,
       "cacMIBCompliances": cacMIBCompliances,
       "cacMIBCompliance": cacMIBCompliance,
       "cacMIBCompliance2": cacMIBCompliance2,
       "cacMIBGroups": cacMIBGroups,
       "cacPriorityGroup": cacPriorityGroup,
       "cacLoginConfigGroup": cacLoginConfigGroup,
       "cacLoginConfigGroupRev1": cacLoginConfigGroupRev1}
)
