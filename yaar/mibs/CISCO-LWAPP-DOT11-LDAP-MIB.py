# SNMP MIB module (CISCO-LWAPP-DOT11-LDAP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LWAPP-DOT11-LDAP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:45:07 2026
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

(cLWlanIndex,) = mibBuilder.importSymbols(
    "CISCO-LWAPP-WLAN-MIB",
    "cLWlanIndex")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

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

(DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoLwappDot11LdapMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 614)
)
if mibBuilder.loadTexts:
    ciscoLwappDot11LdapMIB.setRevisions(
        ("2009-12-10 00:00",
         "2007-01-13 00:00")
    )
if mibBuilder.loadTexts:
    ciscoLwappDot11LdapMIB.setLastUpdated("200912100000Z")
if mibBuilder.loadTexts:
    ciscoLwappDot11LdapMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoLwappDot11LdapMIB.setContactInfo("Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS Email: cs-wnbu-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoLwappDot11LdapMIB.setDescription("This MIB is intended to be implemented on all those devices operating as Central controllers, that terminate the Light Weight Access Point Protocol tunnel from Cisco Light-weight LWAPP Access Points. Information provided by this MIB is used to manage LDAP features on the controller. The relationship between CC and the LWAPP APs can be depicted as follows: +......+ +......+ +......+ + + + + + + + CC + + CC + + CC + + + + + + + +......+ +......+ +......+ .. . . .. . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ + + + + + + + + + AP + + AP + + AP + + AP + + + + + + + + + +......+ +......+ +......+ +......+ . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ + + + + + + + + + MN + + MN + + MN + + MN + + + + + + + + + +......+ +......+ +......+ +......+ The LWAPP tunnel exists between the controller and the APs. The MNs communicate with the APs through the protocol defined by the 802.11 standard. LWAPP APs, upon bootup, discover and join one of the controllers and the controller pushes the configuration, that includes the WLAN parameters, to the LWAPP APs. The APs then encapsulate all the 802.11 frames from wireless clients inside LWAPP frames and forward the LWAPP frames to the controller. GLOSSARY Access Point ( AP ) An entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. LWAPP APs encapsulate all the 802.11 frames in LWAPP frames and sends them to the controller to which it is logically connected. Gratuitous Probe Response (GPR) The Gratuitous Probe Response feature aids in conserving battery power of WLAN-enabled cell phones by providing a high rate packet on the order of tens of milliseconds such that these kind of phones can wake up and wait at predefined intervals, to reduce battery power. The GPR packet is transmitted from the AP at a predefined time interval. Light Weight Access Point Protocol ( LWAPP ) This is a generic protocol that defines the communication between the Access Points and the Central Controller. Mobile Node ( MN ) A roaming 802.11 wireless device in a wireless network associated with an access point. Mobile Node and client are used interchangeably. Lightweight Directory Access Protocol ( LDAP ) LDAP is a protocol used for obtaining directory services and runs over TCP/IP. Transport Layer Security ( TLS ) This is a cryptographic protocol which provides secure communication over the network. REFERENCE [1] Wireless LAN Medium Access Control ( MAC ) and Physical Layer ( PHY ) Specifications [2] Draft-obara-capwap-lwapp-00.txt, IETF Light Weight Access Point Protocol")


# Types definitions


# TEXTUAL-CONVENTIONS



class CldlBindType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("anonymous", 1),
          ("authenticated", 2))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention represents the kind of authentications done by the LDAP server. The semantics are as follows. anonymous(1) - This indicates that the LDAP server accepts anonymous authentication attempts. authenticated(2) - This indicates that the LDAP server authenticates based on the credentials provided in the form of username/password."


# MIB Managed Objects in the order of their OIDs

_CiscoLwappDot11LdapMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoLwappDot11LdapMIBNotifs = _CiscoLwappDot11LdapMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 0)
)
_CiscoLwappDot11LdapMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLwappDot11LdapMIBObjects = _CiscoLwappDot11LdapMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1)
)
_CldlConfig_ObjectIdentity = ObjectIdentity
cldlConfig = _CldlConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1)
)
_CldlServerTable_Object = MibTable
cldlServerTable = _CldlServerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cldlServerTable.setStatus("current")
if mibBuilder.loadTexts:
    cldlServerTable.setDescription("This table lists the information about LDAP servers configured on the controller. Entries are added or deleted by the user through the use of cldlServerRowStatus.")
_CldlServerEntry_Object = MibTableRow
cldlServerEntry = _CldlServerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1, 1, 1)
)
cldlServerEntry.setIndexNames(
    (0, "CISCO-LWAPP-DOT11-LDAP-MIB", "cldlServerIndex"),
)
if mibBuilder.loadTexts:
    cldlServerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cldlServerEntry.setDescription("Each entry corresponds to a row in cldlServerTable and represents the information about an LDAP server the controller would contact for its operations.")


class _CldlServerIndex_Type(Unsigned32):
    """Custom type cldlServerIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CldlServerIndex_Type.__name__ = "Unsigned32"
_CldlServerIndex_Object = MibTableColumn
cldlServerIndex = _CldlServerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1, 1, 1, 1),
    _CldlServerIndex_Type()
)
cldlServerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cldlServerIndex.setStatus("current")
if mibBuilder.loadTexts:
    cldlServerIndex.setDescription("This object uniquely identifies an entry in cldlServerTable.")
_CldlServerAddressType_Type = InetAddressType
_CldlServerAddressType_Object = MibTableColumn
cldlServerAddressType = _CldlServerAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1, 1, 1, 2),
    _CldlServerAddressType_Type()
)
cldlServerAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cldlServerAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cldlServerAddressType.setDescription("This object represents the type of the network address made available through cldlServerAddress.")
_CldlServerAddress_Type = InetAddress
_CldlServerAddress_Object = MibTableColumn
cldlServerAddress = _CldlServerAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1, 1, 1, 3),
    _CldlServerAddress_Type()
)
cldlServerAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cldlServerAddress.setStatus("current")
if mibBuilder.loadTexts:
    cldlServerAddress.setDescription("This object represents the address of the LDAP server that can be contacted by the controller for the purpose of authentication, authorization and accounting.")


class _CldlServerPortNum_Type(InetPortNumber):
    """Custom type cldlServerPortNum based on InetPortNumber"""
    defaultValue = 389


_CldlServerPortNum_Type.__name__ = "InetPortNumber"
_CldlServerPortNum_Object = MibTableColumn
cldlServerPortNum = _CldlServerPortNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1, 1, 1, 4),
    _CldlServerPortNum_Type()
)
cldlServerPortNum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cldlServerPortNum.setStatus("current")
if mibBuilder.loadTexts:
    cldlServerPortNum.setDescription("This object represents the port number at which the controller contacts the LDAP server.")
_CldlServerState_Type = TruthValue
_CldlServerState_Object = MibTableColumn
cldlServerState = _CldlServerState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1, 1, 1, 5),
    _CldlServerState_Type()
)
cldlServerState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cldlServerState.setStatus("current")
if mibBuilder.loadTexts:
    cldlServerState.setDescription("This object indicates whether the LDAP server is currently in use by the controller. A value of 'true' indicates that the LDAP server is in use. A value of 'false' indicates that the LDAP server is not in use.")


class _CldlServerTimeout_Type(Unsigned32):
    """Custom type cldlServerTimeout based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2, 30),
    )


_CldlServerTimeout_Type.__name__ = "Unsigned32"
_CldlServerTimeout_Object = MibTableColumn
cldlServerTimeout = _CldlServerTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1, 1, 1, 6),
    _CldlServerTimeout_Type()
)
cldlServerTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cldlServerTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cldlServerTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cldlServerTimeout.setDescription("This object represents the retransmit time-out value for this LDAP server. If there is no response from the LDAP server, the controller will wait for this duration, before retransmitting.")
_CldlServerUserBase_Type = DisplayString
_CldlServerUserBase_Object = MibTableColumn
cldlServerUserBase = _CldlServerUserBase_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1, 1, 1, 7),
    _CldlServerUserBase_Type()
)
cldlServerUserBase.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cldlServerUserBase.setStatus("current")
if mibBuilder.loadTexts:
    cldlServerUserBase.setDescription("This object represents the name of the sub-tree in the LDAP server that contains the information about all the users in that sub-tree.")
_CldlServerUserNameAttribute_Type = DisplayString
_CldlServerUserNameAttribute_Object = MibTableColumn
cldlServerUserNameAttribute = _CldlServerUserNameAttribute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1, 1, 1, 8),
    _CldlServerUserNameAttribute_Type()
)
cldlServerUserNameAttribute.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cldlServerUserNameAttribute.setStatus("current")
if mibBuilder.loadTexts:
    cldlServerUserNameAttribute.setDescription("This object represents the attribute that stores the name of the user.")
_CldlServerUserName_Type = DisplayString
_CldlServerUserName_Object = MibTableColumn
cldlServerUserName = _CldlServerUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1, 1, 1, 9),
    _CldlServerUserName_Type()
)
cldlServerUserName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cldlServerUserName.setStatus("current")
if mibBuilder.loadTexts:
    cldlServerUserName.setDescription("This object represents the name of the user. This is the value for the attribute identified by cldlServerUserNameAttribute.")


class _CldlServerSecurityEnable_Type(TruthValue):
    """Custom type cldlServerSecurityEnable based on TruthValue"""
    defaultValue = 2


_CldlServerSecurityEnable_Type.__name__ = "TruthValue"
_CldlServerSecurityEnable_Object = MibTableColumn
cldlServerSecurityEnable = _CldlServerSecurityEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1, 1, 1, 10),
    _CldlServerSecurityEnable_Type()
)
cldlServerSecurityEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cldlServerSecurityEnable.setStatus("current")
if mibBuilder.loadTexts:
    cldlServerSecurityEnable.setDescription("This object indicates whether the LDAP transactions are secured. A value of 'true' indicates that all the LDAP transactions of the controller are secured the use of TLS tunnel. A value of 'false' indicates that the LDAP transactions are not secured.")


class _CldlServerStorageType_Type(StorageType):
    """Custom type cldlServerStorageType based on StorageType"""
    defaultValue = 3


_CldlServerStorageType_Type.__name__ = "StorageType"
_CldlServerStorageType_Object = MibTableColumn
cldlServerStorageType = _CldlServerStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1, 1, 1, 11),
    _CldlServerStorageType_Type()
)
cldlServerStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cldlServerStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cldlServerStorageType.setDescription("This object represents the storage type for this conceptual row.")
_CldlServerRowStatus_Type = RowStatus
_CldlServerRowStatus_Object = MibTableColumn
cldlServerRowStatus = _CldlServerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1, 1, 1, 12),
    _CldlServerRowStatus_Type()
)
cldlServerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cldlServerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cldlServerRowStatus.setDescription("This object represents the status column for a conceptual row in this table.")


class _CldlServerBindType_Type(CldlBindType):
    """Custom type cldlServerBindType based on CldlBindType"""
    defaultValue = 1


_CldlServerBindType_Type.__name__ = "CldlBindType"
_CldlServerBindType_Object = MibTableColumn
cldlServerBindType = _CldlServerBindType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1, 1, 1, 13),
    _CldlServerBindType_Type()
)
cldlServerBindType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cldlServerBindType.setStatus("current")
if mibBuilder.loadTexts:
    cldlServerBindType.setDescription("This object represents the kind of authentication the Controller does with the LDAP server.")
_CldlServerAuthBindUserName_Type = SnmpAdminString
_CldlServerAuthBindUserName_Object = MibTableColumn
cldlServerAuthBindUserName = _CldlServerAuthBindUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1, 1, 1, 14),
    _CldlServerAuthBindUserName_Type()
)
cldlServerAuthBindUserName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cldlServerAuthBindUserName.setStatus("current")
if mibBuilder.loadTexts:
    cldlServerAuthBindUserName.setDescription("This object represents the name used by the Controller for the authentication with the LDAP server. For values other than 'authenticated', as identified through cldlServerBindType, this object will be populated with an empty string.")
_CldlServerAuthBindPassword_Type = SnmpAdminString
_CldlServerAuthBindPassword_Object = MibTableColumn
cldlServerAuthBindPassword = _CldlServerAuthBindPassword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1, 1, 1, 15),
    _CldlServerAuthBindPassword_Type()
)
cldlServerAuthBindPassword.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cldlServerAuthBindPassword.setStatus("current")
if mibBuilder.loadTexts:
    cldlServerAuthBindPassword.setDescription("This object represents the password used by the Controller for authentication with the LDAP server. For security purposes, this object will be populated with the string '****', when a valid password has been configured. For values other than 'authenticated', as identified through cldlServerBindType, this object will be populated with an empty string.")
_CldlWlanLdapTable_Object = MibTable
cldlWlanLdapTable = _CldlWlanLdapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cldlWlanLdapTable.setStatus("current")
if mibBuilder.loadTexts:
    cldlWlanLdapTable.setDescription("This table helps to map LDAP servers for WLANs from cldlServerTable through the use of cldlServerIndex. When a client gets associated to a WLAN, the controller uses those LDAP servers that are mapped to that WLAN for access to information about the clients. The creation of a new row in cLWlanConfigTable, through an explicit network management action, results in creation of an entry in this table. Similarly, deletion of a row in cLWlanConfigTable through user action causes the deletion of corresponding row in this table. This table has an one-to-one relationship with cLWlanConfigTable of CISCO-LWAPP-WLAN-MIB. There exists an entry in this table for each corresponding entry in the cLWlanConfigTable.")
_CldlWlanLdapEntry_Object = MibTableRow
cldlWlanLdapEntry = _CldlWlanLdapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1, 2, 1)
)
cldlWlanLdapEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanIndex"),
)
if mibBuilder.loadTexts:
    cldlWlanLdapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cldlWlanLdapEntry.setDescription("Each entry represents a conceptual row in cldlWlanLdapTable and represents the LDAP configuration for a particular WLAN identified by cLWlanIndex.")


class _CldlWlanLdapPrimaryServerIndex_Type(Unsigned32):
    """Custom type cldlWlanLdapPrimaryServerIndex based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CldlWlanLdapPrimaryServerIndex_Type.__name__ = "Unsigned32"
_CldlWlanLdapPrimaryServerIndex_Object = MibTableColumn
cldlWlanLdapPrimaryServerIndex = _CldlWlanLdapPrimaryServerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1, 2, 1, 1),
    _CldlWlanLdapPrimaryServerIndex_Type()
)
cldlWlanLdapPrimaryServerIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cldlWlanLdapPrimaryServerIndex.setStatus("current")
if mibBuilder.loadTexts:
    cldlWlanLdapPrimaryServerIndex.setDescription("The object represents the value that maps to the primary LDAP server for this WLAN. A value of 0 indicates that the primary LDAP server is not configured for this WLAN.")


class _CldlWlanLdapSecondaryServerIndex_Type(Unsigned32):
    """Custom type cldlWlanLdapSecondaryServerIndex based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CldlWlanLdapSecondaryServerIndex_Type.__name__ = "Unsigned32"
_CldlWlanLdapSecondaryServerIndex_Object = MibTableColumn
cldlWlanLdapSecondaryServerIndex = _CldlWlanLdapSecondaryServerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1, 2, 1, 2),
    _CldlWlanLdapSecondaryServerIndex_Type()
)
cldlWlanLdapSecondaryServerIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cldlWlanLdapSecondaryServerIndex.setStatus("current")
if mibBuilder.loadTexts:
    cldlWlanLdapSecondaryServerIndex.setDescription("The object represents the value that maps to the secondary LDAP server for this WLAN. A value of 0 indicates that the primary LDAP server is not configured for this WLAN.")


class _CldlWlanLdapTertiaryServerIndex_Type(Unsigned32):
    """Custom type cldlWlanLdapTertiaryServerIndex based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CldlWlanLdapTertiaryServerIndex_Type.__name__ = "Unsigned32"
_CldlWlanLdapTertiaryServerIndex_Object = MibTableColumn
cldlWlanLdapTertiaryServerIndex = _CldlWlanLdapTertiaryServerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 1, 2, 1, 3),
    _CldlWlanLdapTertiaryServerIndex_Type()
)
cldlWlanLdapTertiaryServerIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cldlWlanLdapTertiaryServerIndex.setStatus("current")
if mibBuilder.loadTexts:
    cldlWlanLdapTertiaryServerIndex.setDescription("The object represents the value that maps to the tertiary LDAP server for this WLAN. A value of 0 indicates that the primary LDAP server is not configured for this WLAN.")
_CldlStatus_ObjectIdentity = ObjectIdentity
cldlStatus = _CldlStatus_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 1, 2)
)
_CiscoLwappDot11LdapMIBConform_ObjectIdentity = ObjectIdentity
ciscoLwappDot11LdapMIBConform = _CiscoLwappDot11LdapMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 2)
)
_CiscoLwappDot11LdapMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoLwappDot11LdapMIBCompliances = _CiscoLwappDot11LdapMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 2, 1)
)
_CiscoLwappDot11LdapMIBGroups_ObjectIdentity = ObjectIdentity
ciscoLwappDot11LdapMIBGroups = _CiscoLwappDot11LdapMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 2, 2)
)

# Managed Objects groups

ciscoLwappDot11LdapMIBConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 2, 2, 1)
)
ciscoLwappDot11LdapMIBConfigGroup.setObjects(
      *(("CISCO-LWAPP-DOT11-LDAP-MIB", "cldlServerAddressType"),
        ("CISCO-LWAPP-DOT11-LDAP-MIB", "cldlServerAddress"),
        ("CISCO-LWAPP-DOT11-LDAP-MIB", "cldlServerPortNum"),
        ("CISCO-LWAPP-DOT11-LDAP-MIB", "cldlServerState"),
        ("CISCO-LWAPP-DOT11-LDAP-MIB", "cldlServerTimeout"),
        ("CISCO-LWAPP-DOT11-LDAP-MIB", "cldlServerUserBase"),
        ("CISCO-LWAPP-DOT11-LDAP-MIB", "cldlServerUserNameAttribute"),
        ("CISCO-LWAPP-DOT11-LDAP-MIB", "cldlServerUserName"),
        ("CISCO-LWAPP-DOT11-LDAP-MIB", "cldlServerSecurityEnable"),
        ("CISCO-LWAPP-DOT11-LDAP-MIB", "cldlServerRowStatus"),
        ("CISCO-LWAPP-DOT11-LDAP-MIB", "cldlServerStorageType"),
        ("CISCO-LWAPP-DOT11-LDAP-MIB", "cldlWlanLdapPrimaryServerIndex"),
        ("CISCO-LWAPP-DOT11-LDAP-MIB", "cldlWlanLdapSecondaryServerIndex"),
        ("CISCO-LWAPP-DOT11-LDAP-MIB", "cldlWlanLdapTertiaryServerIndex"))
)
if mibBuilder.loadTexts:
    ciscoLwappDot11LdapMIBConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappDot11LdapMIBConfigGroup.setDescription("This collection of objects specifies the LDAP configuration on the controller.")

ciscoLwappDot11LdapMIBConfigGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 2, 2, 2)
)
ciscoLwappDot11LdapMIBConfigGroupSup1.setObjects(
      *(("CISCO-LWAPP-DOT11-LDAP-MIB", "cldlServerBindType"),
        ("CISCO-LWAPP-DOT11-LDAP-MIB", "cldlServerAuthBindUserName"),
        ("CISCO-LWAPP-DOT11-LDAP-MIB", "cldlServerAuthBindPassword"))
)
if mibBuilder.loadTexts:
    ciscoLwappDot11LdapMIBConfigGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappDot11LdapMIBConfigGroupSup1.setDescription("This group of objects supplements the ciscoLwappDot11LdapMIBConfigGroup, to configure the information about the Controller's authentication done with the LDAP server.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoLwappDot11LdapMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 2, 1, 1)
)
ciscoLwappDot11LdapMIBCompliance.setObjects(
    ("CISCO-LWAPP-DOT11-LDAP-MIB", "ciscoLwappDot11LdapMIBConfigGroup")
)
if mibBuilder.loadTexts:
    ciscoLwappDot11LdapMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappDot11LdapMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappDot11LdapMIB module.")

ciscoLwappDot11LdapMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 614, 2, 1, 2)
)
ciscoLwappDot11LdapMIBComplianceRev1.setObjects(
      *(("CISCO-LWAPP-DOT11-LDAP-MIB", "ciscoLwappDot11LdapMIBConfigGroup"),
        ("CISCO-LWAPP-DOT11-LDAP-MIB", "ciscoLwappDot11LdapMIBConfigGroupSup1"))
)
if mibBuilder.loadTexts:
    ciscoLwappDot11LdapMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappDot11LdapMIBComplianceRev1.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappDot11LdapMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LWAPP-DOT11-LDAP-MIB",
    **{"CldlBindType": CldlBindType,
       "ciscoLwappDot11LdapMIB": ciscoLwappDot11LdapMIB,
       "ciscoLwappDot11LdapMIBNotifs": ciscoLwappDot11LdapMIBNotifs,
       "ciscoLwappDot11LdapMIBObjects": ciscoLwappDot11LdapMIBObjects,
       "cldlConfig": cldlConfig,
       "cldlServerTable": cldlServerTable,
       "cldlServerEntry": cldlServerEntry,
       "cldlServerIndex": cldlServerIndex,
       "cldlServerAddressType": cldlServerAddressType,
       "cldlServerAddress": cldlServerAddress,
       "cldlServerPortNum": cldlServerPortNum,
       "cldlServerState": cldlServerState,
       "cldlServerTimeout": cldlServerTimeout,
       "cldlServerUserBase": cldlServerUserBase,
       "cldlServerUserNameAttribute": cldlServerUserNameAttribute,
       "cldlServerUserName": cldlServerUserName,
       "cldlServerSecurityEnable": cldlServerSecurityEnable,
       "cldlServerStorageType": cldlServerStorageType,
       "cldlServerRowStatus": cldlServerRowStatus,
       "cldlServerBindType": cldlServerBindType,
       "cldlServerAuthBindUserName": cldlServerAuthBindUserName,
       "cldlServerAuthBindPassword": cldlServerAuthBindPassword,
       "cldlWlanLdapTable": cldlWlanLdapTable,
       "cldlWlanLdapEntry": cldlWlanLdapEntry,
       "cldlWlanLdapPrimaryServerIndex": cldlWlanLdapPrimaryServerIndex,
       "cldlWlanLdapSecondaryServerIndex": cldlWlanLdapSecondaryServerIndex,
       "cldlWlanLdapTertiaryServerIndex": cldlWlanLdapTertiaryServerIndex,
       "cldlStatus": cldlStatus,
       "ciscoLwappDot11LdapMIBConform": ciscoLwappDot11LdapMIBConform,
       "ciscoLwappDot11LdapMIBCompliances": ciscoLwappDot11LdapMIBCompliances,
       "ciscoLwappDot11LdapMIBCompliance": ciscoLwappDot11LdapMIBCompliance,
       "ciscoLwappDot11LdapMIBComplianceRev1": ciscoLwappDot11LdapMIBComplianceRev1,
       "ciscoLwappDot11LdapMIBGroups": ciscoLwappDot11LdapMIBGroups,
       "ciscoLwappDot11LdapMIBConfigGroup": ciscoLwappDot11LdapMIBConfigGroup,
       "ciscoLwappDot11LdapMIBConfigGroupSup1": ciscoLwappDot11LdapMIBConfigGroupSup1}
)
