# SNMP MIB module (CISCO-LOCAL-AUTH-USER-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LOCAL-AUTH-USER-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:43:10 2026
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

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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

(DateAndTime,
 DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoLocalAuthUserMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 798)
)
if mibBuilder.loadTexts:
    ciscoLocalAuthUserMIB.setRevisions(
        ("2013-11-08 00:00",
         "2013-05-09 00:00",
         "2012-07-13 00:00")
    )
if mibBuilder.loadTexts:
    ciscoLocalAuthUserMIB.setLastUpdated("201311080000Z")
if mibBuilder.loadTexts:
    ciscoLocalAuthUserMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoLocalAuthUserMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETSS E-mail: cs-aaa@cisco.com")
if mibBuilder.loadTexts:
    ciscoLocalAuthUserMIB.setDescription("This MIB module defines objects describing users authenticated locally by a Network Access Server (NAS). +--------+ +--------+ +---------+ | | | | | | | Client |<---->| Server |<------>| Network | | | | (NAS) | | | +--------+ +--------+ +---------+ A client is a telnet or SSH user needing access to the NAS box directly. Network user like PPP or dot1x will request NAS box for authentication to access the network. NAS box authenticates user present in the local user database. GLOSSARY Network Access Server ( NAS ) A single point of access to a remote resource and is exclusively used with Authentication, Authorization and Accounting. Point-to-Point Protocol (PPP) A data link protocol commonly used in establishing a direct connection between two networking nodes.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoLocalAuthUserMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoLocalAuthUserMIBNotifs = _CiscoLocalAuthUserMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 0)
)
_CiscoLocalAuthUserMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLocalAuthUserMIBObjects = _CiscoLocalAuthUserMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 1)
)


class _ClauNotifEnable_Type(TruthValue):
    """Custom type clauNotifEnable based on TruthValue"""
    defaultValue = 2


_ClauNotifEnable_Type.__name__ = "TruthValue"
_ClauNotifEnable_Object = MibScalar
clauNotifEnable = _ClauNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 1, 1),
    _ClauNotifEnable_Type()
)
clauNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clauNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    clauNotifEnable.setDescription("This object specifies whether the system generates clauUserAdded1, clauUserDeleted1, clauUserLoggedIn1 and clauUserLoggedOut1 notifications.")
_ClauUserTable_Object = MibTable
clauUserTable = _ClauUserTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 1, 2)
)
if mibBuilder.loadTexts:
    clauUserTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    clauUserTable.setDescription("This table lists the currently configured local users. This table is deprecated and replaced by clauUserConfigTable.")
_ClauUserEntry_Object = MibTableRow
clauUserEntry = _ClauUserEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 1, 2, 1)
)
clauUserEntry.setIndexNames(
    (0, "CISCO-LOCAL-AUTH-USER-MIB", "clauUserIndex"),
)
if mibBuilder.loadTexts:
    clauUserEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    clauUserEntry.setDescription("An entry describes a local user identified by its index. An entry is created or modified when a user is defined with IOS configuration commands via CLI. An entry is removed when a user is undefined with IOS configuration commands via CLI or by automatic expiry of users when lifetime of the user is expired.")


class _ClauUserIndex_Type(Unsigned32):
    """Custom type clauUserIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_ClauUserIndex_Type.__name__ = "Unsigned32"
_ClauUserIndex_Object = MibTableColumn
clauUserIndex = _ClauUserIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 1, 2, 1, 1),
    _ClauUserIndex_Type()
)
clauUserIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clauUserIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    clauUserIndex.setDescription("This object indicates an integer-value that uniquely identifies a local user.")
_ClauUserName_Type = SnmpAdminString
_ClauUserName_Object = MibTableColumn
clauUserName = _ClauUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 1, 2, 1, 2),
    _ClauUserName_Type()
)
clauUserName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clauUserName.setStatus("deprecated")
if mibBuilder.loadTexts:
    clauUserName.setDescription("A textual string containing the name of the locally authenticated user.")


class _ClauUserType_Type(Integer32):
    """Custom type clauUserType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("defaultUser", 1),
          ("lobbyUser", 2),
          ("managementUser", 3),
          ("networkUser", 4),
          ("guestUser", 5))
    )


_ClauUserType_Type.__name__ = "Integer32"
_ClauUserType_Object = MibTableColumn
clauUserType = _ClauUserType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 1, 2, 1, 3),
    _ClauUserType_Type()
)
clauUserType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clauUserType.setStatus("deprecated")
if mibBuilder.loadTexts:
    clauUserType.setDescription("This object indicates the type of local user: defaultUser - Default user account type. lobbyUser - Management user with lobby admin privileges, can create and manage guest user account type. managementUser - Management user account type. networkUser - User requires accessing the network. guestUser - Type of networkUser with lifetime configured such that they can stay alive for a given time period and will expire therafter.")
_ClauUserCreationTime_Type = DateAndTime
_ClauUserCreationTime_Object = MibTableColumn
clauUserCreationTime = _ClauUserCreationTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 1, 2, 1, 4),
    _ClauUserCreationTime_Type()
)
clauUserCreationTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clauUserCreationTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    clauUserCreationTime.setDescription("This object indicates the time the local user was created.")
_ClauUserLifetime_Type = Unsigned32
_ClauUserLifetime_Object = MibTableColumn
clauUserLifetime = _ClauUserLifetime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 1, 2, 1, 5),
    _ClauUserLifetime_Type()
)
clauUserLifetime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clauUserLifetime.setStatus("deprecated")
if mibBuilder.loadTexts:
    clauUserLifetime.setUnits("seconds")
if mibBuilder.loadTexts:
    clauUserLifetime.setDescription("This object indicates the expiry duration of the local user; that is, the duration the local user is valid from the creation time.")
_ClauUserConfigTable_Object = MibTable
clauUserConfigTable = _ClauUserConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 1, 3)
)
if mibBuilder.loadTexts:
    clauUserConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    clauUserConfigTable.setDescription("This table lists the currently configured local users.")
_ClauUserConfigEntry_Object = MibTableRow
clauUserConfigEntry = _ClauUserConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 1, 3, 1)
)
clauUserConfigEntry.setIndexNames(
    (0, "CISCO-LOCAL-AUTH-USER-MIB", "clauUserConfigName"),
)
if mibBuilder.loadTexts:
    clauUserConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    clauUserConfigEntry.setDescription("An entry describes the configured local user.")


class _ClauUserConfigName_Type(OctetString):
    """Custom type clauUserConfigName based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_ClauUserConfigName_Type.__name__ = "OctetString"
_ClauUserConfigName_Object = MibTableColumn
clauUserConfigName = _ClauUserConfigName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 1, 3, 1, 1),
    _ClauUserConfigName_Type()
)
clauUserConfigName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clauUserConfigName.setStatus("current")
if mibBuilder.loadTexts:
    clauUserConfigName.setDescription("A textual string containing the name of the locally authenticated user.")


class _ClauUserConfigType_Type(Integer32):
    """Custom type clauUserConfigType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("defaultUser", 1),
          ("lobbyUser", 2),
          ("managementUser", 3),
          ("networkUser", 4),
          ("guestUser", 5))
    )


_ClauUserConfigType_Type.__name__ = "Integer32"
_ClauUserConfigType_Object = MibTableColumn
clauUserConfigType = _ClauUserConfigType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 1, 3, 1, 2),
    _ClauUserConfigType_Type()
)
clauUserConfigType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clauUserConfigType.setStatus("current")
if mibBuilder.loadTexts:
    clauUserConfigType.setDescription("This object indicates the type of local user: defaultUser - Default user account type. lobbyUser - Management user with lobby admin privileges, can create and manage guest user account type. managementUser - Management user account type. networkUser - User requires accessing the network. guestUser - Type of networkUser with lifetime configured such that they can stay alive for a given time period and will expire therafter.")
_ClauUserConfigCreationTime_Type = DateAndTime
_ClauUserConfigCreationTime_Object = MibTableColumn
clauUserConfigCreationTime = _ClauUserConfigCreationTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 1, 3, 1, 3),
    _ClauUserConfigCreationTime_Type()
)
clauUserConfigCreationTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clauUserConfigCreationTime.setStatus("current")
if mibBuilder.loadTexts:
    clauUserConfigCreationTime.setDescription("This object indicates the time the local user was created.")
_ClauUserConfigLifetime_Type = Unsigned32
_ClauUserConfigLifetime_Object = MibTableColumn
clauUserConfigLifetime = _ClauUserConfigLifetime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 1, 3, 1, 4),
    _ClauUserConfigLifetime_Type()
)
clauUserConfigLifetime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clauUserConfigLifetime.setStatus("current")
if mibBuilder.loadTexts:
    clauUserConfigLifetime.setUnits("seconds")
if mibBuilder.loadTexts:
    clauUserConfigLifetime.setDescription("This object specifies the expiry duration of the local user; that is, the duration the local user is valid from thes creation time.")
_ClauUserConfigPassword_Type = SnmpAdminString
_ClauUserConfigPassword_Object = MibTableColumn
clauUserConfigPassword = _ClauUserConfigPassword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 1, 3, 1, 5),
    _ClauUserConfigPassword_Type()
)
clauUserConfigPassword.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clauUserConfigPassword.setStatus("current")
if mibBuilder.loadTexts:
    clauUserConfigPassword.setDescription("This object specifies the password of the locally authenticated user. When read, this object always returns the value of a non zero-length octet string with asterick value.")
_ClauUserConfigDescription_Type = SnmpAdminString
_ClauUserConfigDescription_Object = MibTableColumn
clauUserConfigDescription = _ClauUserConfigDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 1, 3, 1, 6),
    _ClauUserConfigDescription_Type()
)
clauUserConfigDescription.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clauUserConfigDescription.setStatus("current")
if mibBuilder.loadTexts:
    clauUserConfigDescription.setDescription("This object specifies the description of the local user.")
_ClauUserConfigStorageType_Type = StorageType
_ClauUserConfigStorageType_Object = MibTableColumn
clauUserConfigStorageType = _ClauUserConfigStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 1, 3, 1, 7),
    _ClauUserConfigStorageType_Type()
)
clauUserConfigStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clauUserConfigStorageType.setStatus("current")
if mibBuilder.loadTexts:
    clauUserConfigStorageType.setDescription("The storage type for this conceptual row in the clauUserConfigTable.")
_ClauUserConfigRowStatus_Type = RowStatus
_ClauUserConfigRowStatus_Object = MibTableColumn
clauUserConfigRowStatus = _ClauUserConfigRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 1, 3, 1, 8),
    _ClauUserConfigRowStatus_Type()
)
clauUserConfigRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clauUserConfigRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    clauUserConfigRowStatus.setDescription("This object reflects the status of the row in this table. It can be used for creating, deleting and modifying the entries in this table.")
_CiscoLocalAuthUserMIBConform_ObjectIdentity = ObjectIdentity
ciscoLocalAuthUserMIBConform = _CiscoLocalAuthUserMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 2)
)
_ClauMIBCompliances_ObjectIdentity = ObjectIdentity
clauMIBCompliances = _ClauMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 2, 1)
)
_ClauMIBGroups_ObjectIdentity = ObjectIdentity
clauMIBGroups = _ClauMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 2, 2)
)

# Managed Objects groups

clauMIBMainObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 2, 2, 1)
)
clauMIBMainObjectGroup.setObjects(
      *(("CISCO-LOCAL-AUTH-USER-MIB", "clauNotifEnable"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserType"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserCreationTime"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserLifetime"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserName"))
)
if mibBuilder.loadTexts:
    clauMIBMainObjectGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    clauMIBMainObjectGroup.setDescription("This is a cisco Local Authenticated User MIB Main Object group.")

clauNotifControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 2, 2, 4)
)
clauNotifControlGroup.setObjects(
    ("CISCO-LOCAL-AUTH-USER-MIB", "clauNotifEnable")
)
if mibBuilder.loadTexts:
    clauNotifControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    clauNotifControlGroup.setDescription("A collection of objects providing for configuration of notification control.")

clauUserInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 2, 2, 5)
)
clauUserInfoGroup.setObjects(
      *(("CISCO-LOCAL-AUTH-USER-MIB", "clauUserConfigType"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserConfigCreationTime"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserConfigLifetime"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserConfigPassword"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserConfigDescription"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserConfigStorageType"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserConfigRowStatus"))
)
if mibBuilder.loadTexts:
    clauUserInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    clauUserInfoGroup.setDescription("A collection of objects providing the local user information.")


# Notification objects

clauUserAdded = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 0, 1)
)
clauUserAdded.setObjects(
      *(("CISCO-LOCAL-AUTH-USER-MIB", "clauUserName"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserType"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserLifetime"))
)
if mibBuilder.loadTexts:
    clauUserAdded.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    clauUserAdded.setDescription("This notification indicates when the system has added a user. This notification is deprecated and replaced by clauUserAdded1")

clauUserDeleted = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 0, 2)
)
clauUserDeleted.setObjects(
      *(("CISCO-LOCAL-AUTH-USER-MIB", "clauUserName"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserType"))
)
if mibBuilder.loadTexts:
    clauUserDeleted.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    clauUserDeleted.setDescription("This notification indicates when the system has deleted a user. This notification is deprecated and replaced by clauUserDeleted1")

clauUserLoggedIn = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 0, 3)
)
clauUserLoggedIn.setObjects(
      *(("CISCO-LOCAL-AUTH-USER-MIB", "clauUserName"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserType"))
)
if mibBuilder.loadTexts:
    clauUserLoggedIn.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    clauUserLoggedIn.setDescription("This notification indicates when the user has logged into the system. This notification is deprecated and replaced by clauUserLoggedIn1")

clauUserLoggedOut = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 0, 4)
)
clauUserLoggedOut.setObjects(
      *(("CISCO-LOCAL-AUTH-USER-MIB", "clauUserName"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserType"))
)
if mibBuilder.loadTexts:
    clauUserLoggedOut.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    clauUserLoggedOut.setDescription("This notification indicates when the user has logged out of the system. This notification is deprecated and replaced by clauUserLoggedOut1")

clauUserAdded1 = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 0, 5)
)
clauUserAdded1.setObjects(
      *(("CISCO-LOCAL-AUTH-USER-MIB", "clauUserType"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserLifetime"))
)
if mibBuilder.loadTexts:
    clauUserAdded1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clauUserAdded1.setDescription("This notification indicates when the system has added a user.")

clauUserDeleted1 = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 0, 6)
)
clauUserDeleted1.setObjects(
    ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserType")
)
if mibBuilder.loadTexts:
    clauUserDeleted1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clauUserDeleted1.setDescription("This notification indicates when the system has deleted a user or when user lifetime got expired.")

clauUserLoggedIn1 = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 0, 7)
)
clauUserLoggedIn1.setObjects(
    ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserType")
)
if mibBuilder.loadTexts:
    clauUserLoggedIn1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clauUserLoggedIn1.setDescription("This notification indicates when the user has logged into the system.")

clauUserLoggedOut1 = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 0, 8)
)
clauUserLoggedOut1.setObjects(
    ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserType")
)
if mibBuilder.loadTexts:
    clauUserLoggedOut1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clauUserLoggedOut1.setDescription("This notification indicates when the user has logged out of the system")


# Notifications groups

clauMIBNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 2, 2, 2)
)
clauMIBNotificationGroup.setObjects(
      *(("CISCO-LOCAL-AUTH-USER-MIB", "clauUserAdded"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserDeleted"))
)
if mibBuilder.loadTexts:
    clauMIBNotificationGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    clauMIBNotificationGroup.setDescription("This is a cisco Local Authenticated User MIB Notification group.")

clauMIBNotificationGroup1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 2, 2, 3)
)
clauMIBNotificationGroup1.setObjects(
      *(("CISCO-LOCAL-AUTH-USER-MIB", "clauUserLoggedIn"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserLoggedOut"))
)
if mibBuilder.loadTexts:
    clauMIBNotificationGroup1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    clauMIBNotificationGroup1.setDescription("A collection of notifications about local user login and logout")

clauMIBNotificationGroup2 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 2, 2, 6)
)
clauMIBNotificationGroup2.setObjects(
      *(("CISCO-LOCAL-AUTH-USER-MIB", "clauUserAdded1"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserDeleted1"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserLoggedIn1"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserLoggedOut1"))
)
if mibBuilder.loadTexts:
    clauMIBNotificationGroup2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clauMIBNotificationGroup2.setDescription("A collection of notifications about local user addition, deletion, login and logout.")


# Agent capabilities


# Module compliance

clauMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 2, 1, 1)
)
clauMIBCompliance.setObjects(
      *(("CISCO-LOCAL-AUTH-USER-MIB", "clauMIBMainObjectGroup"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauMIBNotificationGroup"))
)
if mibBuilder.loadTexts:
    clauMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    clauMIBCompliance.setDescription("This is a default module-compliance containing default object groups.")

clauMIBCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 2, 1, 2)
)
clauMIBCompliance1.setObjects(
      *(("CISCO-LOCAL-AUTH-USER-MIB", "clauMIBMainObjectGroup"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauMIBNotificationGroup"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauMIBNotificationGroup1"))
)
if mibBuilder.loadTexts:
    clauMIBCompliance1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    clauMIBCompliance1.setDescription("This is a default module-compliance containing object and notification groups.")

clauMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 798, 2, 1, 3)
)
clauMIBCompliance2.setObjects(
      *(("CISCO-LOCAL-AUTH-USER-MIB", "clauNotifControlGroup"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauUserInfoGroup"),
        ("CISCO-LOCAL-AUTH-USER-MIB", "clauMIBNotificationGroup2"))
)
if mibBuilder.loadTexts:
    clauMIBCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clauMIBCompliance2.setDescription("This is a default module-compliance containing object and notification groups.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LOCAL-AUTH-USER-MIB",
    **{"ciscoLocalAuthUserMIB": ciscoLocalAuthUserMIB,
       "ciscoLocalAuthUserMIBNotifs": ciscoLocalAuthUserMIBNotifs,
       "clauUserAdded": clauUserAdded,
       "clauUserDeleted": clauUserDeleted,
       "clauUserLoggedIn": clauUserLoggedIn,
       "clauUserLoggedOut": clauUserLoggedOut,
       "clauUserAdded1": clauUserAdded1,
       "clauUserDeleted1": clauUserDeleted1,
       "clauUserLoggedIn1": clauUserLoggedIn1,
       "clauUserLoggedOut1": clauUserLoggedOut1,
       "ciscoLocalAuthUserMIBObjects": ciscoLocalAuthUserMIBObjects,
       "clauNotifEnable": clauNotifEnable,
       "clauUserTable": clauUserTable,
       "clauUserEntry": clauUserEntry,
       "clauUserIndex": clauUserIndex,
       "clauUserName": clauUserName,
       "clauUserType": clauUserType,
       "clauUserCreationTime": clauUserCreationTime,
       "clauUserLifetime": clauUserLifetime,
       "clauUserConfigTable": clauUserConfigTable,
       "clauUserConfigEntry": clauUserConfigEntry,
       "clauUserConfigName": clauUserConfigName,
       "clauUserConfigType": clauUserConfigType,
       "clauUserConfigCreationTime": clauUserConfigCreationTime,
       "clauUserConfigLifetime": clauUserConfigLifetime,
       "clauUserConfigPassword": clauUserConfigPassword,
       "clauUserConfigDescription": clauUserConfigDescription,
       "clauUserConfigStorageType": clauUserConfigStorageType,
       "clauUserConfigRowStatus": clauUserConfigRowStatus,
       "ciscoLocalAuthUserMIBConform": ciscoLocalAuthUserMIBConform,
       "clauMIBCompliances": clauMIBCompliances,
       "clauMIBCompliance": clauMIBCompliance,
       "clauMIBCompliance1": clauMIBCompliance1,
       "clauMIBCompliance2": clauMIBCompliance2,
       "clauMIBGroups": clauMIBGroups,
       "clauMIBMainObjectGroup": clauMIBMainObjectGroup,
       "clauMIBNotificationGroup": clauMIBNotificationGroup,
       "clauMIBNotificationGroup1": clauMIBNotificationGroup1,
       "clauNotifControlGroup": clauNotifControlGroup,
       "clauUserInfoGroup": clauUserInfoGroup,
       "clauMIBNotificationGroup2": clauMIBNotificationGroup2}
)
