# SNMP MIB module (CISCO-LWAPP-RLAN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LWAPP-RLAN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:47:17 2026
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

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoLwappRlanMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 856)
)
if mibBuilder.loadTexts:
    ciscoLwappRlanMIB.setRevisions(
        ("2019-06-21 00:00",
         "2019-04-23 00:00",
         "2018-07-20 00:00")
    )
if mibBuilder.loadTexts:
    ciscoLwappRlanMIB.setLastUpdated("201910170000Z")
if mibBuilder.loadTexts:
    ciscoLwappRlanMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoLwappRlanMIB.setContactInfo("Cisco Systems, Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wnbu-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoLwappRlanMIB.setDescription("This MIB is intended to be implemented on all those devices operating as Central Controllers (CC) that terminate the Light Weight Access Point Protocol tunnel from Cisco Light-weight LWAPP Access Points. This MIB helps to manage the RLANs on the controller. The relationship between CC and the LWAPP APs can be depicted as follows: +......+ +......+ +......+ +......+ + + + + + + + + + CC + + CC + + CC + + CC + + + + + + + + + +......+ +......+ +......+ +......+ .. . . . .. . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ +......+ + + + + + + + + + + + AP + + AP + + AP + + AP + + AP + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ . . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ +......+ + + + + + + + + + + + MN + + MN + + MN + + MN + + MN + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ The LWAPP tunnel exists between the controller and the APs. The MNs communicate with the APs through the protocol defined by the 802.11 standard. LWAPP APs, upon bootup, discover and join one of the controllers and the controller pushes the configuration, that includes the RLAN parameters, to the LWAPP APs. The APs then encapsulate all the 802.11 frames from wireless clients inside LWAPP frames and forward the LWAPP frames to the controller. GLOSSARY Access Point ( AP ) An entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. LWAPP APs encapsulate all the 802.11 frames in LWAPP frames and sends it to the controller to which it is logically connected to. Central Controller ( CC ) The central entity that terminates the LWAPP protocol tunnel from the LWAPP APs. Throughout this MIB, this entity also referred to as 'controller'. Light Weight Access Point Protocol ( LWAPP ) This is a generic protocol that defines the communication between the Access Points and the controllers. Mobile Node ( MN ) A roaming 802.11 wireless device in a wireless network associated with an access point. Access Control List ( ACL ) A list of rules used to restrict the traffic reaching an interface or the CPU or RLAN. Each ACL is an ordered set of rules and actions. If a rule matches then the action for that rule is applied to the packet. 802.1x The IEEE ratified standard for enforcing port based access control. This was originally intended for use on wired LANs and later extended for use in 802.11 RLAN environments. This defines an architecture with three main parts - a supplicant (Ex. an 802.11 wireless client), an authenticator (the AP) and an authentication server(a Radius server). The authenticator passes messages back and forth between the supplicant and the authentication server to enable the supplicant get authenticated to the network. Temporal Key Integrity Protocol ( TKIP ) A security protocol defined to enhance the limitations of WEP. Message Integrity Check and per-packet keying on all WEP-encrypted frames are two significant enhancements provided by TKIP to WEP. Cisco Key Integrity Protocol ( CKIP ) A proprietary implementation similar to TKIP. CKIP implements key permutation for protecting the CKIP key against attacks. Other features of CKIP include expansion of encryption key to 16 bytes of length for key protection and MIC to ensure data integrity. Wired Equivalent Privacy ( WEP ) A security method defined by 802.11. WEP uses a symmetric key stream cipher called RC4 to encrypt the data packets. Wi-Fi Protected Access ( WPA ) Wi-Fi Protected Access (WPA and WPA2) are security systems created in response to several serious weaknesses found in Wired Equivalent Privacy (WEP). WPA implements the majority of the IEEE 802.11i standard, and was intended as an intermediate measure to take the place of WEP while 802.11i was prepared. WPA is designed to work with all wireless network interface cards, but not necessarily with first generation wireless access points. RLAN Layer 2 Security RLAN layer 2 (MAC) security defines the encryption and authentication approaches such as 802.1x, WPA, WPA2, CKIP and WEP. POE (Power Over Ethernet) Power over Ethernet or PoE describes any of several standardized or ad-hoc systems which pass electrical power along with data on Ethernet cabling. This allows a single cable to provide both data connection and electrical power to devices such as wireless access points or IP cameras. Multicast Domain Name System (mDNS) This is the underlying protocol that is used for Service advertisement and discovery in technologies like Bonjour, Zero Touch Configuration REFERENCE [1] Wireless LAN Medium Access Control ( MAC ) and Physical Layer ( PHY ) Specifications. [2] Draft-obara-capwap-lwapp-00.txt, IETF Light Weight Access Point Protocol [3] IEEE 802.11 - The original 1 Mbit/s and 2 Mbit/s, 2.4 GHz RF and IR standard.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoLwappRlanMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoLwappRlanMIBNotifs = _CiscoLwappRlanMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 0)
)
_CiscoLwappRlanMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLwappRlanMIBObjects = _CiscoLwappRlanMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1)
)
_CiscoLwappRlanConfig_ObjectIdentity = ObjectIdentity
ciscoLwappRlanConfig = _CiscoLwappRlanConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1)
)
_CLRlanTable_Object = MibTable
cLRlanTable = _CLRlanTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cLRlanTable.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanTable.setDescription("This table represents the RLAN configuration sent by the controller to the APs for their operation. LWAPP APs exchange configuration messages with the controller and get the required configuration for their 802.11 related operations. As part of these messages, the RLAN configuration is pushed by the controller to the LWAPP APs. This table doesn't have any dependencies on other existing tables. By defining cLRlanIndex, the unique identifier for a RLAN, this table provides a common index structure for use in several other new tables that populate information on security related attributes like authentication, encryption, 802.11 parameters, Quality-of-Service attributes etc., that would relate to a particular RLAN. Rows are added or deleted by explicit management actions initiated by the user from a network management station through the cLRlanRowStatus object.")
_CLRlanEntry_Object = MibTableRow
cLRlanEntry = _CLRlanEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 1, 1)
)
cLRlanEntry.setIndexNames(
    (0, "CISCO-LWAPP-RLAN-MIB", "cLRlanIndex"),
)
if mibBuilder.loadTexts:
    cLRlanEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanEntry.setDescription("Each entry in this table represents the RLAN configuration sent by the controller to APs for use during their operations. entries can be added/deleted by explicit management actions by Prime or by user console.")


class _CLRlanIndex_Type(Unsigned32):
    """Custom type cLRlanIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 128),
    )


_CLRlanIndex_Type.__name__ = "Unsigned32"
_CLRlanIndex_Object = MibTableColumn
cLRlanIndex = _CLRlanIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 1, 1, 1),
    _CLRlanIndex_Type()
)
cLRlanIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLRlanIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanIndex.setDescription("This object uniquely identifies one instance of a RLAN on the controller.")
_CLRlanRowStatus_Type = RowStatus
_CLRlanRowStatus_Object = MibTableColumn
cLRlanRowStatus = _CLRlanRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 1, 1, 2),
    _CLRlanRowStatus_Type()
)
cLRlanRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLRlanRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanRowStatus.setDescription("This is the status column for this row and used to create, modify and delete specific instances of rows in this table. This table supports modification of writable objects when the RowStatus is 'active'. The following objects are mandatory for successful creation of an entry: cLRlanIndex cLRlanProfileName.")


class _CLRlanProfileName_Type(SnmpAdminString):
    """Custom type cLRlanProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRlanProfileName_Type.__name__ = "SnmpAdminString"
_CLRlanProfileName_Object = MibTableColumn
cLRlanProfileName = _CLRlanProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 1, 1, 3),
    _CLRlanProfileName_Type()
)
cLRlanProfileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLRlanProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanProfileName.setDescription("This object represents the profile name assigned to this RLAN. The name assigned to a RLAN has to be unique across all the RLANs on the controller. An administrator can assign a meaningful name that could later be used to refer a particular RLAN on the controller. This object cannot be modified when cLRlanRowStatus is 'active'.")


class _CLRlanMacFiltering_Type(SnmpAdminString):
    """Custom type cLRlanMacFiltering based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRlanMacFiltering_Type.__name__ = "SnmpAdminString"
_CLRlanMacFiltering_Object = MibTableColumn
cLRlanMacFiltering = _CLRlanMacFiltering_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 1, 1, 4),
    _CLRlanMacFiltering_Type()
)
cLRlanMacFiltering.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanMacFiltering.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanMacFiltering.setDescription("A type of security policy for Mobile Stations (Clients). This enables filtering of clients by MAC address.")


class _CLRlanAuthList_Type(SnmpAdminString):
    """Custom type cLRlanAuthList based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRlanAuthList_Type.__name__ = "SnmpAdminString"
_CLRlanAuthList_Object = MibTableColumn
cLRlanAuthList = _CLRlanAuthList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 1, 1, 5),
    _CLRlanAuthList_Type()
)
cLRlanAuthList.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanAuthList.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanAuthList.setDescription("This object is used to configure AAA Authentication list for RLAN")
_CLRlanSecurity8021X_Type = TruthValue
_CLRlanSecurity8021X_Object = MibTableColumn
cLRlanSecurity8021X = _CLRlanSecurity8021X_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 1, 1, 6),
    _CLRlanSecurity8021X_Type()
)
cLRlanSecurity8021X.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanSecurity8021X.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanSecurity8021X.setDescription("This object specifies if the dot1x authentication is enabled or not for the RLAN. A value of 'true' indicates that dot1x security is enabled. A value of 'false' indicates that dot1x security is disabled.")
_CLRlanSecurityWebAuth_Type = TruthValue
_CLRlanSecurityWebAuth_Object = MibTableColumn
cLRlanSecurityWebAuth = _CLRlanSecurityWebAuth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 1, 1, 7),
    _CLRlanSecurityWebAuth_Type()
)
cLRlanSecurityWebAuth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanSecurityWebAuth.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanSecurityWebAuth.setDescription("This object specifies if the web authentication is enabled or not for the RLAN. A value of 'true' indicates that web authentication is enabled. A value of 'false' indicates that web authentication is disabled.")


class _CLRlanEapAuthProfileName_Type(SnmpAdminString):
    """Custom type cLRlanEapAuthProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRlanEapAuthProfileName_Type.__name__ = "SnmpAdminString"
_CLRlanEapAuthProfileName_Object = MibTableColumn
cLRlanEapAuthProfileName = _CLRlanEapAuthProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 1, 1, 8),
    _CLRlanEapAuthProfileName_Type()
)
cLRlanEapAuthProfileName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanEapAuthProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanEapAuthProfileName.setDescription("This object uniquely identifies the profile name using which EAP authentication is done for this RLAN")


class _CLRlanEapAuthStatus_Type(TruthValue):
    """Custom type cLRlanEapAuthStatus based on TruthValue"""
    defaultValue = 2


_CLRlanEapAuthStatus_Type.__name__ = "TruthValue"
_CLRlanEapAuthStatus_Object = MibTableColumn
cLRlanEapAuthStatus = _CLRlanEapAuthStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 1, 1, 9),
    _CLRlanEapAuthStatus_Type()
)
cLRlanEapAuthStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanEapAuthStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanEapAuthStatus.setDescription("This object specifies if the EAP authentication is enabled or not for the RLAN. A value of 'true' indicates that EAP authentication is enabled. A value of 'false' indicates that EAP authentication is disabled.")


class _CLRlanWebAuthParameter_Type(SnmpAdminString):
    """Custom type cLRlanWebAuthParameter based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRlanWebAuthParameter_Type.__name__ = "SnmpAdminString"
_CLRlanWebAuthParameter_Object = MibTableColumn
cLRlanWebAuthParameter = _CLRlanWebAuthParameter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 1, 1, 10),
    _CLRlanWebAuthParameter_Type()
)
cLRlanWebAuthParameter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLRlanWebAuthParameter.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanWebAuthParameter.setDescription("This object specifies the Parameter for web authentication for the given RLAN")


class _CLRlanClientLimit_Type(Unsigned32):
    """Custom type cLRlanClientLimit based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10000),
    )


_CLRlanClientLimit_Type.__name__ = "Unsigned32"
_CLRlanClientLimit_Object = MibTableColumn
cLRlanClientLimit = _CLRlanClientLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 1, 1, 11),
    _CLRlanClientLimit_Type()
)
cLRlanClientLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanClientLimit.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanClientLimit.setDescription("This object indicates the maximum number of allowed clients for the given RLAN. Default value 0 indicates no restriction on the client number.")


class _CLRlanStatus_Type(TruthValue):
    """Custom type cLRlanStatus based on TruthValue"""
    defaultValue = 2


_CLRlanStatus_Type.__name__ = "TruthValue"
_CLRlanStatus_Object = MibTableColumn
cLRlanStatus = _CLRlanStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 1, 1, 12),
    _CLRlanStatus_Type()
)
cLRlanStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanStatus.setDescription("This object represents the status of the RLAN. A value of 'true' indicates that RLAN profile is enabled. A value of 'false' indicates that RLAN profile is disabled.")


class _CLRlanWebAuthIpv4Acl_Type(SnmpAdminString):
    """Custom type cLRlanWebAuthIpv4Acl based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRlanWebAuthIpv4Acl_Type.__name__ = "SnmpAdminString"
_CLRlanWebAuthIpv4Acl_Object = MibTableColumn
cLRlanWebAuthIpv4Acl = _CLRlanWebAuthIpv4Acl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 1, 1, 13),
    _CLRlanWebAuthIpv4Acl_Type()
)
cLRlanWebAuthIpv4Acl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanWebAuthIpv4Acl.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanWebAuthIpv4Acl.setDescription("This object represents the pre web Auth IPv4 ACL for the given RLAN.")


class _CLRlanWebAuthIpv6Acl_Type(SnmpAdminString):
    """Custom type cLRlanWebAuthIpv6Acl based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRlanWebAuthIpv6Acl_Type.__name__ = "SnmpAdminString"
_CLRlanWebAuthIpv6Acl_Object = MibTableColumn
cLRlanWebAuthIpv6Acl = _CLRlanWebAuthIpv6Acl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 1, 1, 14),
    _CLRlanWebAuthIpv6Acl_Type()
)
cLRlanWebAuthIpv6Acl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanWebAuthIpv6Acl.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanWebAuthIpv6Acl.setDescription("This object represents the pre web Auth IPv4 ACL for the given RLAN.")


class _CLRlanSecurity8021XAuthList_Type(SnmpAdminString):
    """Custom type cLRlanSecurity8021XAuthList based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRlanSecurity8021XAuthList_Type.__name__ = "SnmpAdminString"
_CLRlanSecurity8021XAuthList_Object = MibTableColumn
cLRlanSecurity8021XAuthList = _CLRlanSecurity8021XAuthList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 1, 1, 15),
    _CLRlanSecurity8021XAuthList_Type()
)
cLRlanSecurity8021XAuthList.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanSecurity8021XAuthList.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanSecurity8021XAuthList.setDescription("This object represents the dot1x authentication list for the given RLAN.")


class _CLRlanMdnsMode_Type(Integer32):
    """Custom type cLRlanMdnsMode based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("bridge", 0),
          ("drop", 1),
          ("gateway", 2))
    )


_CLRlanMdnsMode_Type.__name__ = "Integer32"
_CLRlanMdnsMode_Object = MibTableColumn
cLRlanMdnsMode = _CLRlanMdnsMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 1, 1, 16),
    _CLRlanMdnsMode_Type()
)
cLRlanMdnsMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanMdnsMode.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanMdnsMode.setDescription("This object represents the mdns mode of the Remote Lan 0 indicates RLAN is in Bridge mode for mDNS packets 1 indicates RLAN is is Drop mode for mDNS packets 2 indicates RLAN is in Gateway mode for mDNS packets")
_CLRlanPolicyTable_Object = MibTable
cLRlanPolicyTable = _CLRlanPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cLRlanPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanPolicyTable.setDescription("This table holds the RLAN policies configured on the controller. Each entry is represented by the object cLRlanPolicyEntry.")
_CLRlanPolicyEntry_Object = MibTableRow
cLRlanPolicyEntry = _CLRlanPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1)
)
cLRlanPolicyEntry.setIndexNames(
    (0, "CISCO-LWAPP-RLAN-MIB", "cLRlanPolicyProfileName"),
)
if mibBuilder.loadTexts:
    cLRlanPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanPolicyEntry.setDescription("Each entry in this table represents the RLAN policy configuration sent by the controller to APs for use during their operations. entries can be added/deleted by explicit management actions by NMS or by user console")


class _CLRlanPolicyProfileName_Type(SnmpAdminString):
    """Custom type cLRlanPolicyProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRlanPolicyProfileName_Type.__name__ = "SnmpAdminString"
_CLRlanPolicyProfileName_Object = MibTableColumn
cLRlanPolicyProfileName = _CLRlanPolicyProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 1),
    _CLRlanPolicyProfileName_Type()
)
cLRlanPolicyProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLRlanPolicyProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanPolicyProfileName.setDescription("This object uniquely identifies one instance of a RLAN policy on the controller.")
_CLRlanPolicyRowStatus_Type = RowStatus
_CLRlanPolicyRowStatus_Object = MibTableColumn
cLRlanPolicyRowStatus = _CLRlanPolicyRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 2),
    _CLRlanPolicyRowStatus_Type()
)
cLRlanPolicyRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLRlanPolicyRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanPolicyRowStatus.setDescription("This is the status column for this row and used to create, modify and delete specific instances of rows in this table. This table supports modification of writable objects when the RowStatus is 'active'. The following objects are mandatory for successful creation of an entry: cLRlanPolicyProfileName.")


class _CLRlanPolicyStatus_Type(TruthValue):
    """Custom type cLRlanPolicyStatus based on TruthValue"""
    defaultValue = 2


_CLRlanPolicyStatus_Type.__name__ = "TruthValue"
_CLRlanPolicyStatus_Object = MibTableColumn
cLRlanPolicyStatus = _CLRlanPolicyStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 3),
    _CLRlanPolicyStatus_Type()
)
cLRlanPolicyStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanPolicyStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanPolicyStatus.setDescription("This object specifies whether the RLAN policy is enabled or not. A value of 'true' indicates that RLAN policy profile is enabled. A value of 'false' indicates that RLAN policy profile is disabled.")


class _CLRlanPolicyDesc_Type(SnmpAdminString):
    """Custom type cLRlanPolicyDesc based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRlanPolicyDesc_Type.__name__ = "SnmpAdminString"
_CLRlanPolicyDesc_Object = MibTableColumn
cLRlanPolicyDesc = _CLRlanPolicyDesc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 4),
    _CLRlanPolicyDesc_Type()
)
cLRlanPolicyDesc.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanPolicyDesc.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanPolicyDesc.setDescription("This object describes the policy of RLAN.")


class _CLRlanPolicyIpv4Acl_Type(SnmpAdminString):
    """Custom type cLRlanPolicyIpv4Acl based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRlanPolicyIpv4Acl_Type.__name__ = "SnmpAdminString"
_CLRlanPolicyIpv4Acl_Object = MibTableColumn
cLRlanPolicyIpv4Acl = _CLRlanPolicyIpv4Acl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 5),
    _CLRlanPolicyIpv4Acl_Type()
)
cLRlanPolicyIpv4Acl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanPolicyIpv4Acl.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanPolicyIpv4Acl.setDescription("This object uniquely identifies the name of ipv4 ACL for given RLAN.")


class _CLRlanPolicyIpv6Acl_Type(SnmpAdminString):
    """Custom type cLRlanPolicyIpv6Acl based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRlanPolicyIpv6Acl_Type.__name__ = "SnmpAdminString"
_CLRlanPolicyIpv6Acl_Object = MibTableColumn
cLRlanPolicyIpv6Acl = _CLRlanPolicyIpv6Acl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 6),
    _CLRlanPolicyIpv6Acl_Type()
)
cLRlanPolicyIpv6Acl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanPolicyIpv6Acl.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanPolicyIpv6Acl.setDescription("This object uniquely identifies the name of ipv6 ACL for given RLAN.")


class _CLRlanAAAOverride_Type(TruthValue):
    """Custom type cLRlanAAAOverride based on TruthValue"""
    defaultValue = 2


_CLRlanAAAOverride_Type.__name__ = "TruthValue"
_CLRlanAAAOverride_Object = MibTableColumn
cLRlanAAAOverride = _CLRlanAAAOverride_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 7),
    _CLRlanAAAOverride_Type()
)
cLRlanAAAOverride.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanAAAOverride.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanAAAOverride.setDescription("This object specifies if the AAA override for global parameters is enabled or disabled. A value of 'true' indicates that AAA Override is enabled. A value of 'false' indicates that AAA Override is disabled.")


class _CLRlanCentralSwitching_Type(TruthValue):
    """Custom type cLRlanCentralSwitching based on TruthValue"""
    defaultValue = 1


_CLRlanCentralSwitching_Type.__name__ = "TruthValue"
_CLRlanCentralSwitching_Object = MibTableColumn
cLRlanCentralSwitching = _CLRlanCentralSwitching_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 8),
    _CLRlanCentralSwitching_Type()
)
cLRlanCentralSwitching.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanCentralSwitching.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanCentralSwitching.setDescription("This object specifies if the central switching for RLAN is enabled or disabled. A value of 'true' indicates that Central Switching is enabled. A value of 'false' indicates that Central Switching is disabled.")


class _CLRlanInterface_Type(SnmpAdminString):
    """Custom type cLRlanInterface based on SnmpAdminString"""
    defaultValue = OctetString("1")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRlanInterface_Type.__name__ = "SnmpAdminString"
_CLRlanInterface_Object = MibTableColumn
cLRlanInterface = _CLRlanInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 9),
    _CLRlanInterface_Type()
)
cLRlanInterface.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanInterface.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanInterface.setDescription("This object uniquely identifies the RLAN interface name.")
_CLRlanPoeEnabled_Type = TruthValue
_CLRlanPoeEnabled_Object = MibTableColumn
cLRlanPoeEnabled = _CLRlanPoeEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 10),
    _CLRlanPoeEnabled_Type()
)
cLRlanPoeEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanPoeEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanPoeEnabled.setDescription("This object uniquely identifies RLAN Power Over Ethernet status. A value of 'true' indicates that RLAN POE is enabled. A value of 'false' indicates that RLAN POE is disabled.")


class _CLRlanHostMode_Type(Integer32):
    """Custom type cLRlanHostMode based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("sinlgeHostMode", 0),
          ("multiHostMode", 1),
          ("multiDomainMode", 2))
    )


_CLRlanHostMode_Type.__name__ = "Integer32"
_CLRlanHostMode_Object = MibTableColumn
cLRlanHostMode = _CLRlanHostMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 11),
    _CLRlanHostMode_Type()
)
cLRlanHostMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanHostMode.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanHostMode.setDescription("This object configures the host mode for the RLAN. 0 - SINGLE_HOST_MODE, 1 - MULTI_HOST_MODE, 2 - MULTI_DOMAIN_MODE.")


class _CLRlanViolationMode_Type(Integer32):
    """Custom type cLRlanViolationMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("protect", 0),
          ("replace", 1),
          ("shutdown", 2))
    )


_CLRlanViolationMode_Type.__name__ = "Integer32"
_CLRlanViolationMode_Object = MibTableColumn
cLRlanViolationMode = _CLRlanViolationMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 12),
    _CLRlanViolationMode_Type()
)
cLRlanViolationMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanViolationMode.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanViolationMode.setDescription("This objecti configures the voilation mode for the RLAN. 0 - REPLACE, 1 - SHUTDOWN, 2 - PROTECT")
_CLRlanVoiceVlanId_Type = Unsigned32
_CLRlanVoiceVlanId_Object = MibTableColumn
cLRlanVoiceVlanId = _CLRlanVoiceVlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 13),
    _CLRlanVoiceVlanId_Type()
)
cLRlanVoiceVlanId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanVoiceVlanId.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanVoiceVlanId.setDescription("This object specifies VLAN ID for the voice during the multi domain mode for RLAN on the controller. The host mode (cLRlanHostMode) should be set to multi-domain mode(value: 3).")
_CLRlanDataVlanId_Type = Unsigned32
_CLRlanDataVlanId_Object = MibTableColumn
cLRlanDataVlanId = _CLRlanDataVlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 14),
    _CLRlanDataVlanId_Type()
)
cLRlanDataVlanId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanDataVlanId.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanDataVlanId.setDescription("This object specifies VLAN ID for the data during the multi domain mode for RLAN on the controller. The host mode (cLRlanHostMode) should be set to multi-domain mode(value: 3).")


class _CLRlanBlacklistEnabled_Type(TruthValue):
    """Custom type cLRlanBlacklistEnabled based on TruthValue"""
    defaultValue = 1


_CLRlanBlacklistEnabled_Type.__name__ = "TruthValue"
_CLRlanBlacklistEnabled_Object = MibTableColumn
cLRlanBlacklistEnabled = _CLRlanBlacklistEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 15),
    _CLRlanBlacklistEnabled_Type()
)
cLRlanBlacklistEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanBlacklistEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanBlacklistEnabled.setDescription("This object identifies is the blacklisting is enabled or not for the given RLAN. A value of 'true' indicates that RLAN Blacklisting is enabled. A value of 'false' indicates that RLAN Blacklisting is disabled.")


class _CLRlanBlacklistTimeout_Type(Unsigned32):
    """Custom type cLRlanBlacklistTimeout based on Unsigned32"""
    defaultValue = 60

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CLRlanBlacklistTimeout_Type.__name__ = "Unsigned32"
_CLRlanBlacklistTimeout_Object = MibTableColumn
cLRlanBlacklistTimeout = _CLRlanBlacklistTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 16),
    _CLRlanBlacklistTimeout_Type()
)
cLRlanBlacklistTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanBlacklistTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanBlacklistTimeout.setDescription("This object identifies the timeout duration in seconds for the blacklist in RLAN.")


class _CLRlanAAAPolicyName_Type(SnmpAdminString):
    """Custom type cLRlanAAAPolicyName based on SnmpAdminString"""
    defaultValue = OctetString("default-aaa-policy")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRlanAAAPolicyName_Type.__name__ = "SnmpAdminString"
_CLRlanAAAPolicyName_Object = MibTableColumn
cLRlanAAAPolicyName = _CLRlanAAAPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 17),
    _CLRlanAAAPolicyName_Type()
)
cLRlanAAAPolicyName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanAAAPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanAAAPolicyName.setDescription("This object identifies the AAA policy name for the given RLAN.")


class _CLRlanSessionTimeout_Type(Unsigned32):
    """Custom type cLRlanSessionTimeout based on Unsigned32"""
    defaultValue = 1800

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(20, 86400),
    )


_CLRlanSessionTimeout_Type.__name__ = "Unsigned32"
_CLRlanSessionTimeout_Object = MibTableColumn
cLRlanSessionTimeout = _CLRlanSessionTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 18),
    _CLRlanSessionTimeout_Type()
)
cLRlanSessionTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanSessionTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanSessionTimeout.setDescription("This object identifies the session timeout duration in seconds for RLAN.")
_CLRlanPreAuthEnabled_Type = TruthValue
_CLRlanPreAuthEnabled_Object = MibTableColumn
cLRlanPreAuthEnabled = _CLRlanPreAuthEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 19),
    _CLRlanPreAuthEnabled_Type()
)
cLRlanPreAuthEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanPreAuthEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanPreAuthEnabled.setDescription("This object specifies if the preAuth is enabled or not for the RLAN on the controller. A value of 'true' indicates that RLAN Pre-Authentication is enabled. A value of 'false' indicates that RLAN Pre-Authentication is disabled.")
_CLRlanDhcpServerType_Type = InetAddressType
_CLRlanDhcpServerType_Object = MibTableColumn
cLRlanDhcpServerType = _CLRlanDhcpServerType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 20),
    _CLRlanDhcpServerType_Type()
)
cLRlanDhcpServerType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanDhcpServerType.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanDhcpServerType.setDescription("This object specifies the address type DHCP parameters IP for Remote-LAN.")
_CLRlanDhcpServer_Type = InetAddress
_CLRlanDhcpServer_Object = MibTableColumn
cLRlanDhcpServer = _CLRlanDhcpServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 21),
    _CLRlanDhcpServer_Type()
)
cLRlanDhcpServer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanDhcpServer.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanDhcpServer.setDescription("This object configures the DHCP parameters for Remote-LAN")
_CLRlanRadiusHttpProfiling_Type = TruthValue
_CLRlanRadiusHttpProfiling_Object = MibTableColumn
cLRlanRadiusHttpProfiling = _CLRlanRadiusHttpProfiling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 22),
    _CLRlanRadiusHttpProfiling_Type()
)
cLRlanRadiusHttpProfiling.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanRadiusHttpProfiling.setStatus("deprecated")
if mibBuilder.loadTexts:
    cLRlanRadiusHttpProfiling.setDescription("This object uniquely identifies Client profiling on RLAN in Radius mode based on HTTP attribute. A value of 'true' indicates that Radius HTTP profiling is enabled. A value of 'false' indicates that Radius HTTP profiling is disabled.")
_CLRlanRadiusDhcpProfiling_Type = TruthValue
_CLRlanRadiusDhcpProfiling_Object = MibTableColumn
cLRlanRadiusDhcpProfiling = _CLRlanRadiusDhcpProfiling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 23),
    _CLRlanRadiusDhcpProfiling_Type()
)
cLRlanRadiusDhcpProfiling.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanRadiusDhcpProfiling.setStatus("deprecated")
if mibBuilder.loadTexts:
    cLRlanRadiusDhcpProfiling.setDescription("This object uniquely identifies Client profiling on RLAN in Radius mode based on DHCP attribute. A value of 'true' indicates that Radius DHCP profiling is enabled. A value of 'false' indicates that Radius DHCP profiling is disabled.")
_CLRlanLocalHttpProfiling_Type = TruthValue
_CLRlanLocalHttpProfiling_Object = MibTableColumn
cLRlanLocalHttpProfiling = _CLRlanLocalHttpProfiling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 24),
    _CLRlanLocalHttpProfiling_Type()
)
cLRlanLocalHttpProfiling.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanLocalHttpProfiling.setStatus("deprecated")
if mibBuilder.loadTexts:
    cLRlanLocalHttpProfiling.setDescription("This object uniquely identifies Client profiling on RLAN in local mode based on HTTP attribute. A value of 'true' indicates that Local HTTP profiling is enabled. A value of 'false' indicates that Local HTTP profiling is disabled.")
_CLRlanLocalDhcpProfiling_Type = TruthValue
_CLRlanLocalDhcpProfiling_Object = MibTableColumn
cLRlanLocalDhcpProfiling = _CLRlanLocalDhcpProfiling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 25),
    _CLRlanLocalDhcpProfiling_Type()
)
cLRlanLocalDhcpProfiling.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanLocalDhcpProfiling.setStatus("deprecated")
if mibBuilder.loadTexts:
    cLRlanLocalDhcpProfiling.setDescription("This object uniquely identifies Client profiling on RLAN in local mode based on DHCP attribute. A value of 'true' indicates that Local DHCP profiling is enabled. A value of 'false' indicates that Local DHCP profiling is disabled.")
_CLRlanIpv6IngressStatus_Type = TruthValue
_CLRlanIpv6IngressStatus_Object = MibTableColumn
cLRlanIpv6IngressStatus = _CLRlanIpv6IngressStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 26),
    _CLRlanIpv6IngressStatus_Type()
)
cLRlanIpv6IngressStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanIpv6IngressStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanIpv6IngressStatus.setDescription("This object specifies if the flow monitor on ingress traffic, for IPv6, is enabled or disabled. A value of 'true' indicates that IPv6 Ingress traffic is enabled. A value of 'false' indicates that IPv6 Ingress traffic is disabled.")
_CLRlanIpv6EgressStatus_Type = TruthValue
_CLRlanIpv6EgressStatus_Object = MibTableColumn
cLRlanIpv6EgressStatus = _CLRlanIpv6EgressStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 27),
    _CLRlanIpv6EgressStatus_Type()
)
cLRlanIpv6EgressStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanIpv6EgressStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanIpv6EgressStatus.setDescription("This object specifies if the flow monitor on egress traffic, for IPv6, is enabled or disabled. A value of 'true' indicates that IPv6 Engress traffic is enabled. A value of 'false' indicates that IPv6 Engress traffic is disabled.")
_CLRlanIpv4IngressStatus_Type = TruthValue
_CLRlanIpv4IngressStatus_Object = MibTableColumn
cLRlanIpv4IngressStatus = _CLRlanIpv4IngressStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 28),
    _CLRlanIpv4IngressStatus_Type()
)
cLRlanIpv4IngressStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanIpv4IngressStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanIpv4IngressStatus.setDescription("This object specifies if the flow monitor on ingress traffic, for IPv4, is enabled or disabled. A value of 'true' indicates that IPv4 Ingress traffic is enabled. A value of 'false' indicates that IPv4 Ingress traffic is disabled.")
_CLRlanIpv4EgressStatus_Type = TruthValue
_CLRlanIpv4EgressStatus_Object = MibTableColumn
cLRlanIpv4EgressStatus = _CLRlanIpv4EgressStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 29),
    _CLRlanIpv4EgressStatus_Type()
)
cLRlanIpv4EgressStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanIpv4EgressStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanIpv4EgressStatus.setDescription("This object specifies if the flow monitor on egress traffic, for IPv4, is enabled or disabled. A value of 'true' indicates that IPv4 Engress traffic is enabled. A value of 'false' indicates that IPv4 Engress traffic is disabled.")


class _CLRlanIpv6IngressName_Type(SnmpAdminString):
    """Custom type cLRlanIpv6IngressName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRlanIpv6IngressName_Type.__name__ = "SnmpAdminString"
_CLRlanIpv6IngressName_Object = MibTableColumn
cLRlanIpv6IngressName = _CLRlanIpv6IngressName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 30),
    _CLRlanIpv6IngressName_Type()
)
cLRlanIpv6IngressName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanIpv6IngressName.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanIpv6IngressName.setDescription("This object specifies the Qos profile name for flow monitor on ingress traffic, for IPv6.")


class _CLRlanIpv6EgressName_Type(SnmpAdminString):
    """Custom type cLRlanIpv6EgressName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRlanIpv6EgressName_Type.__name__ = "SnmpAdminString"
_CLRlanIpv6EgressName_Object = MibTableColumn
cLRlanIpv6EgressName = _CLRlanIpv6EgressName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 31),
    _CLRlanIpv6EgressName_Type()
)
cLRlanIpv6EgressName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanIpv6EgressName.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanIpv6EgressName.setDescription("This object specifies the Qos profile name for flow monitor on egress traffic, for IPv6.")


class _CLRlanIpv4IngressName_Type(SnmpAdminString):
    """Custom type cLRlanIpv4IngressName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRlanIpv4IngressName_Type.__name__ = "SnmpAdminString"
_CLRlanIpv4IngressName_Object = MibTableColumn
cLRlanIpv4IngressName = _CLRlanIpv4IngressName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 32),
    _CLRlanIpv4IngressName_Type()
)
cLRlanIpv4IngressName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanIpv4IngressName.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanIpv4IngressName.setDescription("This object specifies the Qos profile name for flow monitor on ingress traffic, for IPv4.")


class _CLRlanIpv4EgressName_Type(SnmpAdminString):
    """Custom type cLRlanIpv4EgressName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRlanIpv4EgressName_Type.__name__ = "SnmpAdminString"
_CLRlanIpv4EgressName_Object = MibTableColumn
cLRlanIpv4EgressName = _CLRlanIpv4EgressName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 33),
    _CLRlanIpv4EgressName_Type()
)
cLRlanIpv4EgressName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanIpv4EgressName.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanIpv4EgressName.setDescription("This object specifies the Qos profile name for flow monitor on egress traffic, for IPv4.")
_CLRlanSplitTunnelGatewayType_Type = InetAddressType
_CLRlanSplitTunnelGatewayType_Object = MibTableColumn
cLRlanSplitTunnelGatewayType = _CLRlanSplitTunnelGatewayType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 34),
    _CLRlanSplitTunnelGatewayType_Type()
)
cLRlanSplitTunnelGatewayType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanSplitTunnelGatewayType.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanSplitTunnelGatewayType.setDescription("This object identifies the IP address type of gateway address for the split tunnel trafficking of the data on RLAN.")
_CLRlanSplitTunnelGateway_Type = InetAddress
_CLRlanSplitTunnelGateway_Object = MibTableColumn
cLRlanSplitTunnelGateway = _CLRlanSplitTunnelGateway_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 35),
    _CLRlanSplitTunnelGateway_Type()
)
cLRlanSplitTunnelGateway.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanSplitTunnelGateway.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanSplitTunnelGateway.setDescription("This object identifies the gateway address for the split tunnel trafficking of the data on RLAN.")
_CLRlanSplitTunnelNetmaskType_Type = InetAddressType
_CLRlanSplitTunnelNetmaskType_Object = MibTableColumn
cLRlanSplitTunnelNetmaskType = _CLRlanSplitTunnelNetmaskType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 36),
    _CLRlanSplitTunnelNetmaskType_Type()
)
cLRlanSplitTunnelNetmaskType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanSplitTunnelNetmaskType.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanSplitTunnelNetmaskType.setDescription("This object identifies the netmask for the split tunnel trafficking of the data on RLAN.")
_CLRlanSplitTunnelNetmask_Type = InetAddress
_CLRlanSplitTunnelNetmask_Object = MibTableColumn
cLRlanSplitTunnelNetmask = _CLRlanSplitTunnelNetmask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 37),
    _CLRlanSplitTunnelNetmask_Type()
)
cLRlanSplitTunnelNetmask.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanSplitTunnelNetmask.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanSplitTunnelNetmask.setDescription("This object identifies the netmask for the split tunnel trafficking of the data on RLAN.")
_CLRlanSplitTunnel_Type = TruthValue
_CLRlanSplitTunnel_Object = MibTableColumn
cLRlanSplitTunnel = _CLRlanSplitTunnel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 38),
    _CLRlanSplitTunnel_Type()
)
cLRlanSplitTunnel.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanSplitTunnel.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanSplitTunnel.setDescription("This object identifies whether the split tunnel traffic movement of the data is enabled. A value of 'true' indicates that split tunnelling is enabled. A value of 'false' indicates that split tunnelling is disabled.")


class _CLRlanAclName_Type(SnmpAdminString):
    """Custom type cLRlanAclName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRlanAclName_Type.__name__ = "SnmpAdminString"
_CLRlanAclName_Object = MibTableColumn
cLRlanAclName = _CLRlanAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 39),
    _CLRlanAclName_Type()
)
cLRlanAclName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanAclName.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanAclName.setDescription("This object identifies the ACL name for the split tunnel data trafficking.")
_CLRlanSplitTunnelOverride_Type = TruthValue
_CLRlanSplitTunnelOverride_Object = MibTableColumn
cLRlanSplitTunnelOverride = _CLRlanSplitTunnelOverride_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 40),
    _CLRlanSplitTunnelOverride_Type()
)
cLRlanSplitTunnelOverride.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanSplitTunnelOverride.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanSplitTunnelOverride.setDescription("This object identifies whether the split tunnel traffic movement of the data is overriden. A value of 'true' indicates that split tunnel override is enabled. A value of 'false' indicates that split tunnel override is disabled.")


class _CLRlanAccountingList_Type(SnmpAdminString):
    """Custom type cLRlanAccountingList based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRlanAccountingList_Type.__name__ = "SnmpAdminString"
_CLRlanAccountingList_Object = MibTableColumn
cLRlanAccountingList = _CLRlanAccountingList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 41),
    _CLRlanAccountingList_Type()
)
cLRlanAccountingList.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanAccountingList.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanAccountingList.setDescription("This object specifies the AAA Accounting list associated to the given RLAN")


class _CLRlanDhcpEnabled_Type(TruthValue):
    """Custom type cLRlanDhcpEnabled based on TruthValue"""
    defaultValue = 2


_CLRlanDhcpEnabled_Type.__name__ = "TruthValue"
_CLRlanDhcpEnabled_Object = MibTableColumn
cLRlanDhcpEnabled = _CLRlanDhcpEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 42),
    _CLRlanDhcpEnabled_Type()
)
cLRlanDhcpEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanDhcpEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanDhcpEnabled.setDescription("This object specifies whether the DHCP is required for the IPv4 of the given RLAN. A value of 'true' indicates that RLAN DHCP is enabled. A value of 'false' indicates that RLAN DHCP is disabled.")


class _CLRlanCentralDhcp_Type(TruthValue):
    """Custom type cLRlanCentralDhcp based on TruthValue"""
    defaultValue = 1


_CLRlanCentralDhcp_Type.__name__ = "TruthValue"
_CLRlanCentralDhcp_Object = MibTableColumn
cLRlanCentralDhcp = _CLRlanCentralDhcp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 43),
    _CLRlanCentralDhcp_Type()
)
cLRlanCentralDhcp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanCentralDhcp.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanCentralDhcp.setDescription("This object specifies if the central dhcp for RLAN is enabled or disabled. A value of 'true' indicates that Central DHCP is enabled. A value of 'false' indicates that Central DHCP is disabled.")


class _CLRlanMdnsPolicy_Type(SnmpAdminString):
    """Custom type cLRlanMdnsPolicy based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CLRlanMdnsPolicy_Type.__name__ = "SnmpAdminString"
_CLRlanMdnsPolicy_Object = MibTableColumn
cLRlanMdnsPolicy = _CLRlanMdnsPolicy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 44),
    _CLRlanMdnsPolicy_Type()
)
cLRlanMdnsPolicy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanMdnsPolicy.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanMdnsPolicy.setDescription("This object specifies the mDNS service policy configured under RLAN")
_CLRlanPowerLevelId_Type = Unsigned32
_CLRlanPowerLevelId_Object = MibTableColumn
cLRlanPowerLevelId = _CLRlanPowerLevelId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 1, 1, 2, 1, 45),
    _CLRlanPowerLevelId_Type()
)
cLRlanPowerLevelId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanPowerLevelId.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanPowerLevelId.setDescription("This object specifies the power level for port")
_CiscoLwappRlanConform_ObjectIdentity = ObjectIdentity
ciscoLwappRlanConform = _CiscoLwappRlanConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 2)
)
_CiscoLwappRlanCompliances_ObjectIdentity = ObjectIdentity
ciscoLwappRlanCompliances = _CiscoLwappRlanCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 2, 1)
)
_CiscoLwappRlanGroups_ObjectIdentity = ObjectIdentity
ciscoLwappRlanGroups = _CiscoLwappRlanGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 2, 2)
)

# Managed Objects groups

ciscoLwappRlanConfigGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 2, 2, 1)
)
ciscoLwappRlanConfigGroup1.setObjects(
      *(("CISCO-LWAPP-RLAN-MIB", "cLRlanRowStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanProfileName"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanMacFiltering"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanAuthList"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSecurity8021X"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSecurityWebAuth"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanEapAuthProfileName"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanEapAuthStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanWebAuthParameter"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanClientLimit"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanWebAuthIpv4Acl"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanWebAuthIpv6Acl"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSecurity8021XAuthList"))
)
if mibBuilder.loadTexts:
    ciscoLwappRlanConfigGroup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappRlanConfigGroup1.setDescription("This collection of objects represents the RLAN policy attributes.")

ciscoLwappRlanConfigGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 2, 2, 2)
)
ciscoLwappRlanConfigGroup2.setObjects(
      *(("CISCO-LWAPP-RLAN-MIB", "cLRlanPolicyRowStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanPolicyStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanPolicyDesc"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanPolicyIpv4Acl"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanPolicyIpv6Acl"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanAAAOverride"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanCentralSwitching"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanInterface"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanPoeEnabled"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanHostMode"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanViolationMode"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanVoiceVlanId"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanDataVlanId"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanBlacklistEnabled"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanBlacklistTimeout"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanAAAPolicyName"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSessionTimeout"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanPreAuthEnabled"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanDhcpServerType"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanDhcpServer"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanRadiusHttpProfiling"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanRadiusDhcpProfiling"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanLocalHttpProfiling"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanLocalDhcpProfiling"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv6IngressStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv6EgressStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv4IngressStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv4EgressStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv6IngressName"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv6EgressName"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv4IngressName"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv4EgressName"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSplitTunnelGatewayType"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSplitTunnelGateway"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSplitTunnelNetmaskType"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSplitTunnelNetmask"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSplitTunnel"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanAclName"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSplitTunnelOverride"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanAccountingList"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanDhcpEnabled"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanCentralDhcp"))
)
if mibBuilder.loadTexts:
    ciscoLwappRlanConfigGroup2.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoLwappRlanConfigGroup2.setDescription("This collection of objects represents the RLAN profile policy attributes.")

ciscoLwappRlanConfigGroup2Sup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 2, 2, 3)
)
ciscoLwappRlanConfigGroup2Sup1.setObjects(
      *(("CISCO-LWAPP-RLAN-MIB", "cLRlanPolicyRowStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanPolicyStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanPolicyDesc"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanPolicyIpv4Acl"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanPolicyIpv6Acl"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanAAAOverride"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanCentralSwitching"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanInterface"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanPoeEnabled"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanHostMode"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanViolationMode"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanVoiceVlanId"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanDataVlanId"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanBlacklistEnabled"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanBlacklistTimeout"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanAAAPolicyName"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSessionTimeout"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanPreAuthEnabled"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanDhcpServerType"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanDhcpServer"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv6IngressStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv6EgressStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv4IngressStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv4EgressStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv6IngressName"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv6EgressName"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv4IngressName"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv4EgressName"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSplitTunnelGatewayType"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSplitTunnelGateway"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSplitTunnelNetmaskType"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSplitTunnelNetmask"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSplitTunnel"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanAclName"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSplitTunnelOverride"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanAccountingList"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanDhcpEnabled"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanCentralDhcp"))
)
if mibBuilder.loadTexts:
    ciscoLwappRlanConfigGroup2Sup1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoLwappRlanConfigGroup2Sup1.setDescription("This collection of objects represents the RLAN profile policy attributes.")

ciscoLwappRlanConfigGroup2Sup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 2, 2, 4)
)
ciscoLwappRlanConfigGroup2Sup2.setObjects(
      *(("CISCO-LWAPP-RLAN-MIB", "cLRlanPolicyRowStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanPolicyStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanPolicyDesc"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanPolicyIpv4Acl"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanPolicyIpv6Acl"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanAAAOverride"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanCentralSwitching"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanInterface"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanPoeEnabled"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanHostMode"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanViolationMode"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanVoiceVlanId"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanDataVlanId"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanBlacklistEnabled"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanBlacklistTimeout"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanAAAPolicyName"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSessionTimeout"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanPreAuthEnabled"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanDhcpServerType"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanDhcpServer"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv6IngressStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv6EgressStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv4IngressStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv4EgressStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv6IngressName"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv6EgressName"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv4IngressName"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanIpv4EgressName"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSplitTunnelGatewayType"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSplitTunnelGateway"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSplitTunnelNetmaskType"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSplitTunnelNetmask"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSplitTunnel"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanAclName"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSplitTunnelOverride"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanAccountingList"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanDhcpEnabled"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanCentralDhcp"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanMdnsPolicy"))
)
if mibBuilder.loadTexts:
    ciscoLwappRlanConfigGroup2Sup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappRlanConfigGroup2Sup2.setDescription("This collection of objects represents the RLAN profile policy attributes.")

ciscoLwappRlanConfigGroup1Sup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 2, 2, 5)
)
ciscoLwappRlanConfigGroup1Sup1.setObjects(
      *(("CISCO-LWAPP-RLAN-MIB", "cLRlanRowStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanProfileName"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanMacFiltering"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanAuthList"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSecurity8021X"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSecurityWebAuth"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanEapAuthProfileName"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanEapAuthStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanWebAuthParameter"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanClientLimit"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanStatus"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanWebAuthIpv4Acl"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanWebAuthIpv6Acl"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanSecurity8021XAuthList"),
        ("CISCO-LWAPP-RLAN-MIB", "cLRlanMdnsMode"))
)
if mibBuilder.loadTexts:
    ciscoLwappRlanConfigGroup1Sup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappRlanConfigGroup1Sup1.setDescription("This collection of objects represents the RLAN policy attributes.")

ciscoLwappRlanConfigGroup2Sup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 2, 2, 6)
)
ciscoLwappRlanConfigGroup2Sup3.setObjects(
    ("CISCO-LWAPP-RLAN-MIB", "cLRlanPowerLevelId")
)
if mibBuilder.loadTexts:
    ciscoLwappRlanConfigGroup2Sup3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappRlanConfigGroup2Sup3.setDescription("This collection of objects represents the RLAN profile policy attributes.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoLwappRlanCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 2, 1, 1)
)
ciscoLwappRlanCompliance.setObjects(
      *(("CISCO-LWAPP-RLAN-MIB", "ciscoLwappRlanConfigGroup1"),
        ("CISCO-LWAPP-RLAN-MIB", "ciscoLwappRlanConfigGroup2"))
)
if mibBuilder.loadTexts:
    ciscoLwappRlanCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappRlanCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappRlanMIB module.")

ciscoLwappRlanComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 2, 1, 2)
)
ciscoLwappRlanComplianceRev1.setObjects(
      *(("CISCO-LWAPP-RLAN-MIB", "ciscoLwappRlanConfigGroup1"),
        ("CISCO-LWAPP-RLAN-MIB", "ciscoLwappRlanConfigGroup2Sup1"))
)
if mibBuilder.loadTexts:
    ciscoLwappRlanComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappRlanComplianceRev1.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappRlanMIB module.")

ciscoLwappRlanComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 2, 1, 3)
)
ciscoLwappRlanComplianceRev2.setObjects(
      *(("CISCO-LWAPP-RLAN-MIB", "ciscoLwappRlanConfigGroup1Sup1"),
        ("CISCO-LWAPP-RLAN-MIB", "ciscoLwappRlanConfigGroup2Sup2"))
)
if mibBuilder.loadTexts:
    ciscoLwappRlanComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappRlanComplianceRev2.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappRlanMIB module.")

ciscoLwappRlanComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 856, 2, 1, 4)
)
ciscoLwappRlanComplianceRev3.setObjects(
      *(("CISCO-LWAPP-RLAN-MIB", "ciscoLwappRlanConfigGroup1Sup1"),
        ("CISCO-LWAPP-RLAN-MIB", "ciscoLwappRlanConfigGroup2Sup2"),
        ("CISCO-LWAPP-RLAN-MIB", "ciscoLwappRlanConfigGroup2Sup3"))
)
if mibBuilder.loadTexts:
    ciscoLwappRlanComplianceRev3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappRlanComplianceRev3.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappRlanMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LWAPP-RLAN-MIB",
    **{"ciscoLwappRlanMIB": ciscoLwappRlanMIB,
       "ciscoLwappRlanMIBNotifs": ciscoLwappRlanMIBNotifs,
       "ciscoLwappRlanMIBObjects": ciscoLwappRlanMIBObjects,
       "ciscoLwappRlanConfig": ciscoLwappRlanConfig,
       "cLRlanTable": cLRlanTable,
       "cLRlanEntry": cLRlanEntry,
       "cLRlanIndex": cLRlanIndex,
       "cLRlanRowStatus": cLRlanRowStatus,
       "cLRlanProfileName": cLRlanProfileName,
       "cLRlanMacFiltering": cLRlanMacFiltering,
       "cLRlanAuthList": cLRlanAuthList,
       "cLRlanSecurity8021X": cLRlanSecurity8021X,
       "cLRlanSecurityWebAuth": cLRlanSecurityWebAuth,
       "cLRlanEapAuthProfileName": cLRlanEapAuthProfileName,
       "cLRlanEapAuthStatus": cLRlanEapAuthStatus,
       "cLRlanWebAuthParameter": cLRlanWebAuthParameter,
       "cLRlanClientLimit": cLRlanClientLimit,
       "cLRlanStatus": cLRlanStatus,
       "cLRlanWebAuthIpv4Acl": cLRlanWebAuthIpv4Acl,
       "cLRlanWebAuthIpv6Acl": cLRlanWebAuthIpv6Acl,
       "cLRlanSecurity8021XAuthList": cLRlanSecurity8021XAuthList,
       "cLRlanMdnsMode": cLRlanMdnsMode,
       "cLRlanPolicyTable": cLRlanPolicyTable,
       "cLRlanPolicyEntry": cLRlanPolicyEntry,
       "cLRlanPolicyProfileName": cLRlanPolicyProfileName,
       "cLRlanPolicyRowStatus": cLRlanPolicyRowStatus,
       "cLRlanPolicyStatus": cLRlanPolicyStatus,
       "cLRlanPolicyDesc": cLRlanPolicyDesc,
       "cLRlanPolicyIpv4Acl": cLRlanPolicyIpv4Acl,
       "cLRlanPolicyIpv6Acl": cLRlanPolicyIpv6Acl,
       "cLRlanAAAOverride": cLRlanAAAOverride,
       "cLRlanCentralSwitching": cLRlanCentralSwitching,
       "cLRlanInterface": cLRlanInterface,
       "cLRlanPoeEnabled": cLRlanPoeEnabled,
       "cLRlanHostMode": cLRlanHostMode,
       "cLRlanViolationMode": cLRlanViolationMode,
       "cLRlanVoiceVlanId": cLRlanVoiceVlanId,
       "cLRlanDataVlanId": cLRlanDataVlanId,
       "cLRlanBlacklistEnabled": cLRlanBlacklistEnabled,
       "cLRlanBlacklistTimeout": cLRlanBlacklistTimeout,
       "cLRlanAAAPolicyName": cLRlanAAAPolicyName,
       "cLRlanSessionTimeout": cLRlanSessionTimeout,
       "cLRlanPreAuthEnabled": cLRlanPreAuthEnabled,
       "cLRlanDhcpServerType": cLRlanDhcpServerType,
       "cLRlanDhcpServer": cLRlanDhcpServer,
       "cLRlanRadiusHttpProfiling": cLRlanRadiusHttpProfiling,
       "cLRlanRadiusDhcpProfiling": cLRlanRadiusDhcpProfiling,
       "cLRlanLocalHttpProfiling": cLRlanLocalHttpProfiling,
       "cLRlanLocalDhcpProfiling": cLRlanLocalDhcpProfiling,
       "cLRlanIpv6IngressStatus": cLRlanIpv6IngressStatus,
       "cLRlanIpv6EgressStatus": cLRlanIpv6EgressStatus,
       "cLRlanIpv4IngressStatus": cLRlanIpv4IngressStatus,
       "cLRlanIpv4EgressStatus": cLRlanIpv4EgressStatus,
       "cLRlanIpv6IngressName": cLRlanIpv6IngressName,
       "cLRlanIpv6EgressName": cLRlanIpv6EgressName,
       "cLRlanIpv4IngressName": cLRlanIpv4IngressName,
       "cLRlanIpv4EgressName": cLRlanIpv4EgressName,
       "cLRlanSplitTunnelGatewayType": cLRlanSplitTunnelGatewayType,
       "cLRlanSplitTunnelGateway": cLRlanSplitTunnelGateway,
       "cLRlanSplitTunnelNetmaskType": cLRlanSplitTunnelNetmaskType,
       "cLRlanSplitTunnelNetmask": cLRlanSplitTunnelNetmask,
       "cLRlanSplitTunnel": cLRlanSplitTunnel,
       "cLRlanAclName": cLRlanAclName,
       "cLRlanSplitTunnelOverride": cLRlanSplitTunnelOverride,
       "cLRlanAccountingList": cLRlanAccountingList,
       "cLRlanDhcpEnabled": cLRlanDhcpEnabled,
       "cLRlanCentralDhcp": cLRlanCentralDhcp,
       "cLRlanMdnsPolicy": cLRlanMdnsPolicy,
       "cLRlanPowerLevelId": cLRlanPowerLevelId,
       "ciscoLwappRlanConform": ciscoLwappRlanConform,
       "ciscoLwappRlanCompliances": ciscoLwappRlanCompliances,
       "ciscoLwappRlanCompliance": ciscoLwappRlanCompliance,
       "ciscoLwappRlanComplianceRev1": ciscoLwappRlanComplianceRev1,
       "ciscoLwappRlanComplianceRev2": ciscoLwappRlanComplianceRev2,
       "ciscoLwappRlanComplianceRev3": ciscoLwappRlanComplianceRev3,
       "ciscoLwappRlanGroups": ciscoLwappRlanGroups,
       "ciscoLwappRlanConfigGroup1": ciscoLwappRlanConfigGroup1,
       "ciscoLwappRlanConfigGroup2": ciscoLwappRlanConfigGroup2,
       "ciscoLwappRlanConfigGroup2Sup1": ciscoLwappRlanConfigGroup2Sup1,
       "ciscoLwappRlanConfigGroup2Sup2": ciscoLwappRlanConfigGroup2Sup2,
       "ciscoLwappRlanConfigGroup1Sup1": ciscoLwappRlanConfigGroup1Sup1,
       "ciscoLwappRlanConfigGroup2Sup3": ciscoLwappRlanConfigGroup2Sup3}
)
