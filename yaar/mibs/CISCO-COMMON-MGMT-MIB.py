# SNMP MIB module (CISCO-COMMON-MGMT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-COMMON-MGMT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:10:26 2026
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

(usmNoAuthProtocol,
 usmNoPrivProtocol) = mibBuilder.importSymbols(
    "SNMP-USER-BASED-SM-MIB",
    "usmNoAuthProtocol",
    "usmNoPrivProtocol")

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
 dod,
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
    "dod",
    "iso")

(AutonomousType,
 DateAndTime,
 DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "AutonomousType",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoCommonMgmtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 443)
)
if mibBuilder.loadTexts:
    ciscoCommonMgmtMIB.setRevisions(
        ("2008-06-13 00:00",
         "2005-06-23 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCommonMgmtMIB.setLastUpdated("200806130000Z")
if mibBuilder.loadTexts:
    ciscoCommonMgmtMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoCommonMgmtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553 -NETS E-mail: cs-san@cisco.com")
if mibBuilder.loadTexts:
    ciscoCommonMgmtMIB.setDescription("MIB module for integrating different elements of managing a device. For example, different device access methods like SNMP, CLI, XML and so on have different set of users which are used to communicate with the device. The ccmCommonUserTable provides framework to create one set of users which is common across all the device access methods. So, this MIB serves as a framework to integrate management of different access methods.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoCommonMgmtNotifs_ObjectIdentity = ObjectIdentity
ciscoCommonMgmtNotifs = _CiscoCommonMgmtNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 0)
)
_CiscoCommonMgmtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCommonMgmtMIBObjects = _CiscoCommonMgmtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1)
)
_CcmUserConfig_ObjectIdentity = ObjectIdentity
ccmUserConfig = _CcmUserConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1)
)


class _CcmCommonMaxUsers_Type(Unsigned32):
    """Custom type ccmCommonMaxUsers based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CcmCommonMaxUsers_Type.__name__ = "Unsigned32"
_CcmCommonMaxUsers_Object = MibScalar
ccmCommonMaxUsers = _CcmCommonMaxUsers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1, 1),
    _CcmCommonMaxUsers_Type()
)
ccmCommonMaxUsers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCommonMaxUsers.setStatus("current")
if mibBuilder.loadTexts:
    ccmCommonMaxUsers.setDescription("Maximum number of common users that can be configured on this device. i.e., the maximum number of entries in the ccmCommonUserTable. 0 means maximum number of users is dynamically determined, e.g., depending on memory availability.")


class _CcmCommonUsers_Type(Unsigned32):
    """Custom type ccmCommonUsers based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CcmCommonUsers_Type.__name__ = "Unsigned32"
_CcmCommonUsers_Object = MibScalar
ccmCommonUsers = _CcmCommonUsers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1, 2),
    _CcmCommonUsers_Type()
)
ccmCommonUsers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCommonUsers.setStatus("current")
if mibBuilder.loadTexts:
    ccmCommonUsers.setDescription("Number of common users that are currently configured on this device. i.e., the number of entries in the ccmCommonUserTable.")


class _CcmCommonUsersGlobalEnforcePriv_Type(TruthValue):
    """Custom type ccmCommonUsersGlobalEnforcePriv based on TruthValue"""
    defaultValue = 2


_CcmCommonUsersGlobalEnforcePriv_Type.__name__ = "TruthValue"
_CcmCommonUsersGlobalEnforcePriv_Object = MibScalar
ccmCommonUsersGlobalEnforcePriv = _CcmCommonUsersGlobalEnforcePriv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1, 3),
    _CcmCommonUsersGlobalEnforcePriv_Type()
)
ccmCommonUsersGlobalEnforcePriv.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmCommonUsersGlobalEnforcePriv.setStatus("current")
if mibBuilder.loadTexts:
    ccmCommonUsersGlobalEnforcePriv.setDescription("This object specifies whether the SNMP agent enforces the use of encryption for SNMPv3 messages globally on all the users in the system. The 'vacmAccessSecurityLevel' determines the acceptable security levels per group and is set to noAuthnoPriv default unless otherwise configured. The actual access to the mib objects in a SNMP message is controlled by vacmAccessTable. This object provides the configuration at a higher level to enforce privacy without any introspection of the mib objects in the SNMP message. When the privacy is enforced globally, for any SNMPv3 PDU request with securityLevel of either 'noAuthNoPriv' and 'authNoPriv', the SNMP agent responds with an 'authorizationError'.")
_CcmCommonUserLastChange_Type = DateAndTime
_CcmCommonUserLastChange_Object = MibScalar
ccmCommonUserLastChange = _CcmCommonUserLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1, 4),
    _CcmCommonUserLastChange_Type()
)
ccmCommonUserLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCommonUserLastChange.setStatus("current")
if mibBuilder.loadTexts:
    ccmCommonUserLastChange.setDescription("The local date and time when the user database - ccmCommonUserTable configuration was last changed. This object will be set to zero on power cycle or on reboot of the system. Also, if the clock is changed on local system it is set to zero.")
_CcmCommonUserTable_Object = MibTable
ccmCommonUserTable = _CcmCommonUserTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1, 5)
)
if mibBuilder.loadTexts:
    ccmCommonUserTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmCommonUserTable.setDescription("This table lists all the common users configured on this device. A common user is a user who is common across SNMP, CLI and other device access methods. Certain access methods might need the user created to be standard compliant. For example - for SNMP, the user created need to be compliant to RFC 3414 (SNMP-USER-BASED-SM-MIB). When a common user is created in this table, a corresponding SNMP user is created in the 'usmUserTable' with corresponding instance of usmUserStorageType set to readOnly . Similarly when a common user is deleted from this table, the corresponding entry in the 'usmUserTable' is deleted.")
_CcmCommonUserEntry_Object = MibTableRow
ccmCommonUserEntry = _CcmCommonUserEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1, 5, 1)
)
ccmCommonUserEntry.setIndexNames(
    (0, "CISCO-COMMON-MGMT-MIB", "ccmCommonUserName"),
)
if mibBuilder.loadTexts:
    ccmCommonUserEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmCommonUserEntry.setDescription("An entry (conceptual row) in the ccmCommonUserTable.")


class _CcmCommonUserName_Type(SnmpAdminString):
    """Custom type ccmCommonUserName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CcmCommonUserName_Type.__name__ = "SnmpAdminString"
_CcmCommonUserName_Object = MibTableColumn
ccmCommonUserName = _CcmCommonUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1, 5, 1, 1),
    _CcmCommonUserName_Type()
)
ccmCommonUserName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmCommonUserName.setStatus("current")
if mibBuilder.loadTexts:
    ccmCommonUserName.setDescription("Name of the common user.")


class _CcmCommonUserPassword_Type(DisplayString):
    """Custom type ccmCommonUserPassword based on DisplayString"""
    defaultHexValue = ""


_CcmCommonUserPassword_Type.__name__ = "DisplayString"
_CcmCommonUserPassword_Object = MibTableColumn
ccmCommonUserPassword = _CcmCommonUserPassword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1, 5, 1, 2),
    _CcmCommonUserPassword_Type()
)
ccmCommonUserPassword.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccmCommonUserPassword.setStatus("current")
if mibBuilder.loadTexts:
    ccmCommonUserPassword.setDescription("Password of the common user. For SNMP, this password is used for both authentication and privacy. For CLI and XML, it is used for authentication only. A zero-length string is always returned when this object is read.")


class _CcmCommonUserExpiryDate_Type(DateAndTime):
    """Custom type ccmCommonUserExpiryDate based on DateAndTime"""
    defaultHexValue = "0000000000000000000000"


_CcmCommonUserExpiryDate_Type.__name__ = "DateAndTime"
_CcmCommonUserExpiryDate_Object = MibTableColumn
ccmCommonUserExpiryDate = _CcmCommonUserExpiryDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1, 5, 1, 3),
    _CcmCommonUserExpiryDate_Type()
)
ccmCommonUserExpiryDate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccmCommonUserExpiryDate.setStatus("current")
if mibBuilder.loadTexts:
    ccmCommonUserExpiryDate.setDescription("The date on which this user will expire. Note that non-date related octets in this object are ignored. If the all the date related octets have value '00'H, then user never expires.")


class _CcmCommonUserSshKeyFilename_Type(SnmpAdminString):
    """Custom type ccmCommonUserSshKeyFilename based on SnmpAdminString"""
    defaultHexValue = ""

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CcmCommonUserSshKeyFilename_Type.__name__ = "SnmpAdminString"
_CcmCommonUserSshKeyFilename_Object = MibTableColumn
ccmCommonUserSshKeyFilename = _CcmCommonUserSshKeyFilename_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1, 5, 1, 4),
    _CcmCommonUserSshKeyFilename_Type()
)
ccmCommonUserSshKeyFilename.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccmCommonUserSshKeyFilename.setStatus("current")
if mibBuilder.loadTexts:
    ccmCommonUserSshKeyFilename.setDescription("The name of the file storing the SSH public key. The SSH public key is used to authenticate the SSH session for this user. Note that this object applies to only CLI user. The content within SSH Key file can be one of the following: - SSH Public Key in OpenSSH format - SSH Public Key in IETF SECSH (Commercial SSH public key format) - SSH Client Certificate in PEM (privacy-enhanced mail format) from which the public key will be extracted - SSH Client Certificate DN (Distinguished Name) for certificate based authentication This object is used to configure the SSH public key for a user. When this object is read, the agent may return a zero length string. However, the value of the corresponding instance of ccmCommonUserSshKeyConfigured should indicate if the key is configured or not.")
_CcmCommonUserSshKeyConfigured_Type = TruthValue
_CcmCommonUserSshKeyConfigured_Object = MibTableColumn
ccmCommonUserSshKeyConfigured = _CcmCommonUserSshKeyConfigured_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1, 5, 1, 5),
    _CcmCommonUserSshKeyConfigured_Type()
)
ccmCommonUserSshKeyConfigured.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCommonUserSshKeyConfigured.setStatus("current")
if mibBuilder.loadTexts:
    ccmCommonUserSshKeyConfigured.setDescription("This object specifies whether the user corresponding to this entry is configured with SSH public key. The value of 'true' indicates that the user is configured with SSH public key. The value of 'false' indicates the user is not configured with SSH public key.")


class _CcmCommonUserSNMPAuthProtocol_Type(AutonomousType):
    """Custom type ccmCommonUserSNMPAuthProtocol based on AutonomousType"""
    defaultValue = (1, 3, 6, 1, 6, 3, 10, 1, 1, 1)


_CcmCommonUserSNMPAuthProtocol_Type.__name__ = "AutonomousType"
_CcmCommonUserSNMPAuthProtocol_Object = MibTableColumn
ccmCommonUserSNMPAuthProtocol = _CcmCommonUserSNMPAuthProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1, 5, 1, 6),
    _CcmCommonUserSNMPAuthProtocol_Type()
)
ccmCommonUserSNMPAuthProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccmCommonUserSNMPAuthProtocol.setStatus("current")
if mibBuilder.loadTexts:
    ccmCommonUserSNMPAuthProtocol.setDescription("An indication of whether messages sent on behalf of this user to/from the SNMP engine can be authenticated, and if so, the type of authentication protocol which is used. An instance of this object is created concurrently with the creation of any other object instance for the same user (i.e., as part of the processing of the set operation which creates the first object instance in the same conceptual row). If an initial set operation (i.e. at row creation time) tries to set a value for an unknown or unsupported protocol, then a 'wrongValue' error must be returned. Once instantiated, the value of such an instance of this object can only be changed via a set operation to the value of the usmNoAuthProtocol. If a set operation tries to change the value of an existing instance of this object to any value other than usmNoAuthProtocol, then an 'inconsistentValue' error must be returned. If a set operation tries to set the value to the usmNoAuthProtocol while the ccmCommonUserSNMPPrivProtocol value in the same row is not equal to usmNoPrivProtocol, then an 'inconsistentValue' error must be returned. That means that an SNMP command generator application must first ensure that the usmUserPrivProtocol is set to the usmNoPrivProtocol value before it can set the usmUserAuthProtocol value to usmNoAuthProtocol. The value of an instance of this object directly maps to a corresponding instance of usmUserAuthProtocol in the usmUserTable.")


class _CcmCommonUserSNMPPrivProtocol_Type(AutonomousType):
    """Custom type ccmCommonUserSNMPPrivProtocol based on AutonomousType"""
    defaultValue = (1, 3, 6, 1, 6, 3, 10, 1, 2, 1)


_CcmCommonUserSNMPPrivProtocol_Type.__name__ = "AutonomousType"
_CcmCommonUserSNMPPrivProtocol_Object = MibTableColumn
ccmCommonUserSNMPPrivProtocol = _CcmCommonUserSNMPPrivProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1, 5, 1, 7),
    _CcmCommonUserSNMPPrivProtocol_Type()
)
ccmCommonUserSNMPPrivProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccmCommonUserSNMPPrivProtocol.setStatus("current")
if mibBuilder.loadTexts:
    ccmCommonUserSNMPPrivProtocol.setDescription("An indication of whether messages sent on behalf of this user to/from the SNMP engine can be protected from disclosure, and if so, the type of privacy protocol which is used. An instance of this object is created concurrently with the creation of any other object instance for the same user (i.e., as part of the processing of the set operation which creates the first object instance in the same conceptual row). If an initial set operation (i.e. at row creation time) tries to set a value for an unknown or unsupported protocol, then a 'wrongValue' error must be returned. Once instantiated, the value of such an instance of this object can only be changed via a set operation to the value of the usmNoPrivProtocol. If a set operation tries to change the value of an existing instance of this object to any value other than usmNoPrivProtocol, then an 'inconsistentValue' error must be returned. Note that if any privacy protocol is used, then you must also use an authentication protocol. In other words, if usmUserPrivProtocol is set to anything else than usmNoPrivProtocol, then the corresponding instance of usmUserAuthProtocol cannot have a value of usmNoAuthProtocol. If it does, then an 'inconsistentValue' error must be returned. The value of an instance of this object directly maps to a corresponding instance of usmUserPrivProtocol in the usmUserTable.")


class _CcmCommonUserCredType_Type(Integer32):
    """Custom type ccmCommonUserCredType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("localCredentialStore", 2),
          ("remoteCredentialStore", 3))
    )


_CcmCommonUserCredType_Type.__name__ = "Integer32"
_CcmCommonUserCredType_Object = MibTableColumn
ccmCommonUserCredType = _CcmCommonUserCredType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1, 5, 1, 8),
    _CcmCommonUserCredType_Type()
)
ccmCommonUserCredType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCommonUserCredType.setStatus("current")
if mibBuilder.loadTexts:
    ccmCommonUserCredType.setDescription("The type of the credential store of the user. When a row is created in this table by a user, the user entry is created in a credential store local to the device. In case of remote authentication mechanism like AAA Server based authentication, credentials are stored in other(remote) system/device.")


class _CcmCommonUserStorageType_Type(StorageType):
    """Custom type ccmCommonUserStorageType based on StorageType"""
    defaultValue = 3


_CcmCommonUserStorageType_Type.__name__ = "StorageType"
_CcmCommonUserStorageType_Object = MibTableColumn
ccmCommonUserStorageType = _CcmCommonUserStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1, 5, 1, 9),
    _CcmCommonUserStorageType_Type()
)
ccmCommonUserStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccmCommonUserStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ccmCommonUserStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_CcmCommonUserRowStatus_Type = RowStatus
_CcmCommonUserRowStatus_Object = MibTableColumn
ccmCommonUserRowStatus = _CcmCommonUserRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1, 5, 1, 10),
    _CcmCommonUserRowStatus_Type()
)
ccmCommonUserRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccmCommonUserRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccmCommonUserRowStatus.setDescription("Status of the user.")
_CcmCommonUserRoleTable_Object = MibTable
ccmCommonUserRoleTable = _CcmCommonUserRoleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1, 6)
)
if mibBuilder.loadTexts:
    ccmCommonUserRoleTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmCommonUserRoleTable.setDescription("This table provides a mechanism to map a common user represented by ccmCommonUserName to one or more roles. These roles provide access control policies for a principal. Note that all the roles used in the this table have to be present in the commonRoleTable of CISCO-COMMON-ROLES-MIB. For Common User - Role assignments created in this table, for SNMP user access, the corresponding entries are created in the vacmSecurityToGroupTable (of SNMP-VIEW-BASED-ACM-MIB) in line with View-based Access Control Model (RFC3415) and cvacmSecurityToGroupTable (of CISCO-SNMP-VACM-EXT-MIB) to represent all the mappings. All such instances in SNMP tables are created with corresponding StorageType set to readOnly. Note that it is not necessary to update this table if the user-role mapping data is changed using corresponding access methods. e.g., if the SNMPv3 user-group mapping using vacmSecurityToGroupTable and cvacmSecurityToGroupTable is changed, it is not necessary to reflect that change in this table.")
_CcmCommonUserRoleEntry_Object = MibTableRow
ccmCommonUserRoleEntry = _CcmCommonUserRoleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1, 6, 1)
)
ccmCommonUserRoleEntry.setIndexNames(
    (0, "CISCO-COMMON-MGMT-MIB", "ccmCommonUserName"),
    (0, "CISCO-COMMON-MGMT-MIB", "ccmCommonUserRoleName"),
)
if mibBuilder.loadTexts:
    ccmCommonUserRoleEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmCommonUserRoleEntry.setDescription("An entry (conceptual row) in the ccmCommonUserRoleTable.")


class _CcmCommonUserRoleName_Type(SnmpAdminString):
    """Custom type ccmCommonUserRoleName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CcmCommonUserRoleName_Type.__name__ = "SnmpAdminString"
_CcmCommonUserRoleName_Object = MibTableColumn
ccmCommonUserRoleName = _CcmCommonUserRoleName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1, 6, 1, 1),
    _CcmCommonUserRoleName_Type()
)
ccmCommonUserRoleName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmCommonUserRoleName.setStatus("current")
if mibBuilder.loadTexts:
    ccmCommonUserRoleName.setDescription("Name of the role.")


class _CcmCommonUserRoleStorageType_Type(StorageType):
    """Custom type ccmCommonUserRoleStorageType based on StorageType"""
    defaultValue = 3


_CcmCommonUserRoleStorageType_Type.__name__ = "StorageType"
_CcmCommonUserRoleStorageType_Object = MibTableColumn
ccmCommonUserRoleStorageType = _CcmCommonUserRoleStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1, 6, 1, 2),
    _CcmCommonUserRoleStorageType_Type()
)
ccmCommonUserRoleStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccmCommonUserRoleStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ccmCommonUserRoleStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_CcmCommonUserRoleRowStatus_Type = RowStatus
_CcmCommonUserRoleRowStatus_Object = MibTableColumn
ccmCommonUserRoleRowStatus = _CcmCommonUserRoleRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1, 6, 1, 3),
    _CcmCommonUserRoleRowStatus_Type()
)
ccmCommonUserRoleRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccmCommonUserRoleRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccmCommonUserRoleRowStatus.setDescription("Status of the role list entry.")


class _CcmCommonUserCacheTimeout_Type(Unsigned32):
    """Custom type ccmCommonUserCacheTimeout based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 86400),
    )


_CcmCommonUserCacheTimeout_Type.__name__ = "Unsigned32"
_CcmCommonUserCacheTimeout_Object = MibScalar
ccmCommonUserCacheTimeout = _CcmCommonUserCacheTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 1, 1, 7),
    _CcmCommonUserCacheTimeout_Type()
)
ccmCommonUserCacheTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmCommonUserCacheTimeout.setStatus("current")
if mibBuilder.loadTexts:
    ccmCommonUserCacheTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    ccmCommonUserCacheTimeout.setDescription("This object specifies maximum timeout value for caching the user credentials in the local system. Such caching is used in remote authentication mechanism like AAA Server based authentication. This applies to the common user entries as represented by 'ccmCommonUserTable' where the value of 'ccmCommonUserCredType' is 'remoteCredentialStore'.")
_CiscoCommonMgmtMIBConform_ObjectIdentity = ObjectIdentity
ciscoCommonMgmtMIBConform = _CiscoCommonMgmtMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 2)
)
_CiscoCommonMgmtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCommonMgmtMIBCompliances = _CiscoCommonMgmtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 2, 1)
)
_CiscoCommonMgmtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCommonMgmtMIBGroups = _CiscoCommonMgmtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 2, 2)
)

# Managed Objects groups

ccmConfigurationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 2, 2, 1)
)
ccmConfigurationGroup.setObjects(
      *(("CISCO-COMMON-MGMT-MIB", "ccmCommonMaxUsers"),
        ("CISCO-COMMON-MGMT-MIB", "ccmCommonUsers"),
        ("CISCO-COMMON-MGMT-MIB", "ccmCommonUsersGlobalEnforcePriv"),
        ("CISCO-COMMON-MGMT-MIB", "ccmCommonUserLastChange"),
        ("CISCO-COMMON-MGMT-MIB", "ccmCommonUserPassword"),
        ("CISCO-COMMON-MGMT-MIB", "ccmCommonUserExpiryDate"),
        ("CISCO-COMMON-MGMT-MIB", "ccmCommonUserSshKeyFilename"),
        ("CISCO-COMMON-MGMT-MIB", "ccmCommonUserSshKeyConfigured"),
        ("CISCO-COMMON-MGMT-MIB", "ccmCommonUserSNMPAuthProtocol"),
        ("CISCO-COMMON-MGMT-MIB", "ccmCommonUserSNMPPrivProtocol"),
        ("CISCO-COMMON-MGMT-MIB", "ccmCommonUserCredType"),
        ("CISCO-COMMON-MGMT-MIB", "ccmCommonUserStorageType"),
        ("CISCO-COMMON-MGMT-MIB", "ccmCommonUserRowStatus"),
        ("CISCO-COMMON-MGMT-MIB", "ccmCommonUserRoleStorageType"),
        ("CISCO-COMMON-MGMT-MIB", "ccmCommonUserRoleRowStatus"))
)
if mibBuilder.loadTexts:
    ccmConfigurationGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmConfigurationGroup.setDescription("A collection of objects for Common Management configuration.")

ccmCacheTimeoutConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 2, 2, 2)
)
ccmCacheTimeoutConfigGroup.setObjects(
    ("CISCO-COMMON-MGMT-MIB", "ccmCommonUserCacheTimeout")
)
if mibBuilder.loadTexts:
    ccmCacheTimeoutConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmCacheTimeoutConfigGroup.setDescription("A collection of objects for configuring timeout value for caching the user credentials in the local system.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoCommonMgmtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 2, 1, 1)
)
ciscoCommonMgmtMIBCompliance.setObjects(
    ("CISCO-COMMON-MGMT-MIB", "ccmConfigurationGroup")
)
if mibBuilder.loadTexts:
    ciscoCommonMgmtMIBCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoCommonMgmtMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-COMMON-MGMT-MIB.")

ciscoCommonMgmtMIBCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 443, 2, 1, 2)
)
ciscoCommonMgmtMIBCompliance1.setObjects(
      *(("CISCO-COMMON-MGMT-MIB", "ccmConfigurationGroup"),
        ("CISCO-COMMON-MGMT-MIB", "ccmCacheTimeoutConfigGroup"))
)
if mibBuilder.loadTexts:
    ciscoCommonMgmtMIBCompliance1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCommonMgmtMIBCompliance1.setDescription("The compliance statement for entities which implement the CISCO-COMMON-MGMT-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-COMMON-MGMT-MIB",
    **{"ciscoCommonMgmtMIB": ciscoCommonMgmtMIB,
       "ciscoCommonMgmtNotifs": ciscoCommonMgmtNotifs,
       "ciscoCommonMgmtMIBObjects": ciscoCommonMgmtMIBObjects,
       "ccmUserConfig": ccmUserConfig,
       "ccmCommonMaxUsers": ccmCommonMaxUsers,
       "ccmCommonUsers": ccmCommonUsers,
       "ccmCommonUsersGlobalEnforcePriv": ccmCommonUsersGlobalEnforcePriv,
       "ccmCommonUserLastChange": ccmCommonUserLastChange,
       "ccmCommonUserTable": ccmCommonUserTable,
       "ccmCommonUserEntry": ccmCommonUserEntry,
       "ccmCommonUserName": ccmCommonUserName,
       "ccmCommonUserPassword": ccmCommonUserPassword,
       "ccmCommonUserExpiryDate": ccmCommonUserExpiryDate,
       "ccmCommonUserSshKeyFilename": ccmCommonUserSshKeyFilename,
       "ccmCommonUserSshKeyConfigured": ccmCommonUserSshKeyConfigured,
       "ccmCommonUserSNMPAuthProtocol": ccmCommonUserSNMPAuthProtocol,
       "ccmCommonUserSNMPPrivProtocol": ccmCommonUserSNMPPrivProtocol,
       "ccmCommonUserCredType": ccmCommonUserCredType,
       "ccmCommonUserStorageType": ccmCommonUserStorageType,
       "ccmCommonUserRowStatus": ccmCommonUserRowStatus,
       "ccmCommonUserRoleTable": ccmCommonUserRoleTable,
       "ccmCommonUserRoleEntry": ccmCommonUserRoleEntry,
       "ccmCommonUserRoleName": ccmCommonUserRoleName,
       "ccmCommonUserRoleStorageType": ccmCommonUserRoleStorageType,
       "ccmCommonUserRoleRowStatus": ccmCommonUserRoleRowStatus,
       "ccmCommonUserCacheTimeout": ccmCommonUserCacheTimeout,
       "ciscoCommonMgmtMIBConform": ciscoCommonMgmtMIBConform,
       "ciscoCommonMgmtMIBCompliances": ciscoCommonMgmtMIBCompliances,
       "ciscoCommonMgmtMIBCompliance": ciscoCommonMgmtMIBCompliance,
       "ciscoCommonMgmtMIBCompliance1": ciscoCommonMgmtMIBCompliance1,
       "ciscoCommonMgmtMIBGroups": ciscoCommonMgmtMIBGroups,
       "ccmConfigurationGroup": ccmConfigurationGroup,
       "ccmCacheTimeoutConfigGroup": ccmCacheTimeoutConfigGroup}
)
