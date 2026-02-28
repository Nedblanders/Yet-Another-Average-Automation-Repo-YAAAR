# SNMP MIB module (CISCO-LWAPP-WLAN-POLICY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LWAPP-WLAN-POLICY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:48:38 2026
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

ciscoCapwapWlanPolicyMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 853)
)
if mibBuilder.loadTexts:
    ciscoCapwapWlanPolicyMIB.setRevisions(
        ("2023-01-23 00:00",
         "2021-01-20 00:00",
         "2019-11-20 00:00",
         "2019-07-23 00:00",
         "2019-03-15 00:00",
         "2019-01-18 00:00",
         "2018-08-20 00:00",
         "2018-03-19 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCapwapWlanPolicyMIB.setLastUpdated("202301230000Z")
if mibBuilder.loadTexts:
    ciscoCapwapWlanPolicyMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoCapwapWlanPolicyMIB.setContactInfo("Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wnbu-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoCapwapWlanPolicyMIB.setDescription("This MIB is intended to be implemented on all those devices operating as Central Controllers (CC) that terminate the Light Weight Access Point Protocol tunnel from Cisco Light-weight LWAPP Access Points. This MIB helps to manage the WLANs on the controller. The relationship between CC and the LWAPP APs can be depicted as follows: +......+ +......+ +......+ +......+ + + + + + + + + + CC + + CC + + CC + + CC + + + + + + + + + +......+ +......+ +......+ +......+ .. . . . .. . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ +......+ + + + + + + + + + + + AP + + AP + + AP + + AP + + AP + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ . . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ +......+ + + + + + + + + + + + MN + + MN + + MN + + MN + + MN + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ The LWAPP tunnel exists between the controller and the APs. The MNs communicate with the APs through the protocol defined by the 802.11 standard. LWAPP APs, upon bootup, discover and join one of the controllers and the controller pushes the configuration, that includes the WLAN parameters, to the LWAPP APs. The APs then encapsulate all the 802.11 frames from wireless clients inside LWAPP frames and forward the LWAPP frames to the controller. GLOSSARY Access Point ( AP ) An entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. LWAPP APs encapsulate all the 802.11 frames in LWAPP frames and sends it to the controller to which it is logically connected to. Central Controller ( CC ) The central entity that terminates the LWAPP protocol tunnel from the LWAPP APs. Throughout this MIB, this entity also referred to as 'controller'. Light Weight Access Point Protocol ( LWAPP ) This is a generic protocol that defines the communication between the Access Points and the controllers. Mobile Node ( MN ) A roaming 802.11 wireless device in a wireless network associated with an access point. Access Control List ( ACL ) A list of rules used to restrict the traffic reaching an interface or the CPU or WLAN. Each ACL is an ordered set of rules and actions. If a rule matches then the action for that rule is applied to the packet. 802.1x The IEEE ratified standard for enforcing port based access control. This was originally intended for use on wired LANs and later extended for use in 802.11 WLAN environments. This defines an architecture with three main parts - a supplicant (Ex. an 802.11 wireless client), an authenticator (the AP) and an authentication server(a Radius server). The authenticator passes messages back and forth between the supplicant and the authentication server to enable the supplicant get authenticated to the network. Temporal Key Integrity Protocol ( TKIP ) A security protocol defined to enhance the limitations of WEP. Message Integrity Check and per-packet keying on all WEP-encrypted frames are two significant enhancements provided by TKIP to WEP. Cisco Key Integrity Protocol ( CKIP ) A proprietary implementation similar to TKIP. CKIP implements key permutation for protecting the CKIP key against attacks. Other features of CKIP include expansion of encryption key to 16 bytes of length for key protection and MIC to ensure data integrity. Wired Equivalent Privacy ( WEP ) A security method defined by 802.11. WEP uses a symmetric key stream cipher called RC4 to encrypt the data packets. Wi-Fi Protected Access ( WPA ) Wi-Fi Protected Access (WPA and WPA2) are security systems created in response to several serious weaknesses found in Wired Equivalent Privacy (WEP). WPA implements the majority of the IEEE 802.11i standard, and was intended as an intermediate measure to take the place of WEP while 802.11i was prepared. WPA is designed to work with all wireless network interface cards, but not necessarily with first generation wireless access points. WLAN Layer 2 Security WLAN layer 2 (MAC) security defines the encryption and authentication approaches such as 802.1x, WPA, WPA2, CKIP and WEP. Delivery Traffic Indication Map ( DTIM ) DTIM is measured in beacon intervals and is the time period during which multicast/broadcast packets are sent to clients. This helps client to go in Power Saving mode and helps to save battery power. Network Admission Control (NAC) Cisco NAC uses the network infrastructure to enforce security policy compliance on all devices that seek to access network computing resources. With the Cisco NAC appliance, network administrators can authenticate, authorize, evaluate, and remediate wired, wireless, and remote users and their machines prior to network access. The Cisco NAC appliance identifies whether networked devices such as laptops, IP phones, or game consoles are compliant with network security policies, and repairs any vulnerabilities before it permits access to the network. Out of Band (OOB) Out-of-band deployments require user traffic to traverse through the NAC appliance only within authentication, posture assessment, and remediation. When a user is authenticated and passes all policy checks, the traffic is switched normally through the network and bypasses the NAC server. Band Select The 2.4 GHz band is congested and clients have to contend with numerous performance challenges. These consist of interference from Bluetooth, microwave ovens, cordless phones, etc.; protection mechanisms from 802.11b legacy clients; and co-channel interference from other access points due to 802.11bg?s limit of three non-overlapping channels. Allowing client Wi-Fi radios capable of dual band (2.4 and 5 GHz) operation move to the less congested 5 GHz radios would improve the overall performance of the network. The Band Select algorithm is based on probe response suppression on clients 2.4G radio. The feature is OFF by default and has to be manually switched ON globally for a WLC. It can be optionally over-ridden per-SSID to disallow it. Network Access Identifier ( NAI ) In order to provide roaming services, it is necessary to have a standardized method for identifying users. NAI is actually the user identity submitted by the client during network authentication. KTS (Key Telephone System) Key Telephone System is an alternative to a private branch exchange (PBX) phone system. A KTS is equipped with several buttons that allow a caller to directly select outgoing lines or incoming calls, and use intercom and conference facilities. NAS-ID (Network Access Server Identifier) NAS-ID string is sent to Radius server by WLC (as radius client) via authentication request, which can be used to classify users to different groups then radius server can reply a customized authentication response. Quality of Service (QoS) The quality of service (QoS) refers to several related aspects of telephony and computer networks that allow the transport of traffic with special requirements. In particular, much technology has been developed to allow computer networks to become as useful as telephone networks for audio conversations, as well as supporting new applications with even stricter service demands. Virtual LAN (VLAN) In computer networking, virtual local area network, virtual LAN or VLAN is a concept of partitioning a physical network, so that distinct broadcast domains are created. This is usually achieved on switch or router devices. Application Visibility and Control (AVC) Application visibility and control (AVC) refers to the capability of a network to identify which layer 7 applications are producing the flows traversing the network. This information is typically presented as packet or byte statistics. Netflow is used to specify which information is to be collected for each flow. Multicast Domain Name System (mDNS) This is the underlying protocol that is used for Service advertisement and discovery in technologies like Bonjour, Zero Touch Configuration REFERENCE [1] Wireless LAN Medium Access Control ( MAC ) and Physical Layer ( PHY ) Specifications. [2] Draft-obara-capwap-lwapp-00.txt, IETF Light Weight Access Point Protocol [3] IEEE 802.11 - The original 1 Mbit/s and 2 Mbit/s, 2.4 GHz RF and IR standard.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoLwappWlanPolicyMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoLwappWlanPolicyMIBNotifs = _CiscoLwappWlanPolicyMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 0)
)
_CiscoLwappWlanPolicyMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLwappWlanPolicyMIBObjects = _CiscoLwappWlanPolicyMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1)
)
_CiscoLwappWlanPolicyConfig_ObjectIdentity = ObjectIdentity
ciscoLwappWlanPolicyConfig = _CiscoLwappWlanPolicyConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2)
)
_CLWlanPolicyConfigTable_Object = MibTable
cLWlanPolicyConfigTable = _CLWlanPolicyConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cLWlanPolicyConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyConfigTable.setDescription("This table represents the WLAN policy configuration sent by the controller to the LWAPP APs for their operation. LWAPP APs exchange configuration messages with the controller and get the required configuration for their 802.11 related operations. As part of these messages, the WLAN configuration is pushed by the controller to the LWAPP APs. Rows are added or deleted by explicit management actions initiated by the user from a network management station through the cLWlanPlcyRowStatus object.")
_CLWlanPolicyConfigEntry_Object = MibTableRow
cLWlanPolicyConfigEntry = _CLWlanPolicyConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1)
)
cLWlanPolicyConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanWlanPolicyName"),
)
if mibBuilder.loadTexts:
    cLWlanPolicyConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyConfigEntry.setDescription("Each entry in this table represents the WLAN policy configuration sent by the controller to LWAPP APs for use during their operations. Entries can be added/deleted by explicit management actions by NMS or by user console.")


class _CLWlanWlanPolicyName_Type(SnmpAdminString):
    """Custom type cLWlanWlanPolicyName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CLWlanWlanPolicyName_Type.__name__ = "SnmpAdminString"
_CLWlanWlanPolicyName_Object = MibTableColumn
cLWlanWlanPolicyName = _CLWlanWlanPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 1),
    _CLWlanWlanPolicyName_Type()
)
cLWlanWlanPolicyName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLWlanWlanPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanWlanPolicyName.setDescription("This object specifies one instance of a WLAN policy on the controller.")
_CLWlanPlcyRowStatus_Type = RowStatus
_CLWlanPlcyRowStatus_Object = MibTableColumn
cLWlanPlcyRowStatus = _CLWlanPlcyRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 2),
    _CLWlanPlcyRowStatus_Type()
)
cLWlanPlcyRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanPlcyRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPlcyRowStatus.setDescription("This object specifies the status column for this row and used to create, modify and delete specific instances of rows in this table. This table supports modification of writable objects when the RowStatus is 'active'. The following objects are mandatory for successful creation of an entry: cLWlanPolicyName.")


class _CLWlanPolicyDescription_Type(SnmpAdminString):
    """Custom type cLWlanPolicyDescription based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanPolicyDescription_Type.__name__ = "SnmpAdminString"
_CLWlanPolicyDescription_Object = MibTableColumn
cLWlanPolicyDescription = _CLWlanPolicyDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 3),
    _CLWlanPolicyDescription_Type()
)
cLWlanPolicyDescription.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyDescription.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyDescription.setDescription("This object specifies the description associated to this WLAN policy.This can be any user defined string.")


class _CLWlanPolicyInterfaceName_Type(SnmpAdminString):
    """Custom type cLWlanPolicyInterfaceName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CLWlanPolicyInterfaceName_Type.__name__ = "SnmpAdminString"
_CLWlanPolicyInterfaceName_Object = MibTableColumn
cLWlanPolicyInterfaceName = _CLWlanPolicyInterfaceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 4),
    _CLWlanPolicyInterfaceName_Type()
)
cLWlanPolicyInterfaceName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyInterfaceName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyInterfaceName.setDescription("This object represents the interface attached to the wireless lan.")


class _CLWlanPolicyCentralSwitchMode_Type(TruthValue):
    """Custom type cLWlanPolicyCentralSwitchMode based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyCentralSwitchMode_Type.__name__ = "TruthValue"
_CLWlanPolicyCentralSwitchMode_Object = MibTableColumn
cLWlanPolicyCentralSwitchMode = _CLWlanPolicyCentralSwitchMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 5),
    _CLWlanPolicyCentralSwitchMode_Type()
)
cLWlanPolicyCentralSwitchMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyCentralSwitchMode.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyCentralSwitchMode.setDescription("This object allows the user to enable or disable Central switching for wlan. A value of 'true' indicates Central Switching is enabled and Local Switching is disabled. A value of 'false' indicates Cental Switching is disabled and Local Switching is enabled.")


class _CLWlanPolicyCentralAuthMode_Type(TruthValue):
    """Custom type cLWlanPolicyCentralAuthMode based on TruthValue"""
    defaultValue = 1


_CLWlanPolicyCentralAuthMode_Type.__name__ = "TruthValue"
_CLWlanPolicyCentralAuthMode_Object = MibTableColumn
cLWlanPolicyCentralAuthMode = _CLWlanPolicyCentralAuthMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 6),
    _CLWlanPolicyCentralAuthMode_Type()
)
cLWlanPolicyCentralAuthMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyCentralAuthMode.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyCentralAuthMode.setDescription("This object allows the user to enable or disable central authentication for the wlan. A value of 'true' indicates central authentication is enabled. A value of 'false' indicates local authentication is disabled.")


class _CLWlanPolicyDhcpCentral_Type(TruthValue):
    """Custom type cLWlanPolicyDhcpCentral based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyDhcpCentral_Type.__name__ = "TruthValue"
_CLWlanPolicyDhcpCentral_Object = MibTableColumn
cLWlanPolicyDhcpCentral = _CLWlanPolicyDhcpCentral_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 7),
    _CLWlanPolicyDhcpCentral_Type()
)
cLWlanPolicyDhcpCentral.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyDhcpCentral.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyDhcpCentral.setDescription("This object indicates the behavior of the Access Point when switching the data frames of the clients associated to it through the WLAN policy identified by policy profile name. A value of 'true' indicates dhcp central is enabled. A value of 'false' indicates dhcp central is disabled. Note that the value of 'true' will be effective only if the WLAN is configured on a Access Point.")


class _CLWlanPolicyNatPatEnabled_Type(TruthValue):
    """Custom type cLWlanPolicyNatPatEnabled based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyNatPatEnabled_Type.__name__ = "TruthValue"
_CLWlanPolicyNatPatEnabled_Object = MibTableColumn
cLWlanPolicyNatPatEnabled = _CLWlanPolicyNatPatEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 9),
    _CLWlanPolicyNatPatEnabled_Type()
)
cLWlanPolicyNatPatEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyNatPatEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyNatPatEnabled.setDescription("This object specifies whether Network Address Translation (NAT) and Port Address Translation (PAT) are enabled on this WLAN. This can be enabled only when cLReapWlanDhcpCentral is set to 'true'. A value of 'true' indicates NATPAT is enabled. A value of 'false' indicates NATPAT is disabled. Note that the value of 'true' will be effective only if the WLAN is configured as Locally Switched.")


class _CLWlanPolicyAssocCentral_Type(TruthValue):
    """Custom type cLWlanPolicyAssocCentral based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyAssocCentral_Type.__name__ = "TruthValue"
_CLWlanPolicyAssocCentral_Object = MibTableColumn
cLWlanPolicyAssocCentral = _CLWlanPolicyAssocCentral_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 10),
    _CLWlanPolicyAssocCentral_Type()
)
cLWlanPolicyAssocCentral.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyAssocCentral.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyAssocCentral.setDescription("This object indicates the behavior of the REAP when handling the (re-)association management frames from associated to it through the WLAN policy identified by policy profile name. A value of 'true' indicates AssocCentral is enabled. A value of 'false' indicates AssocCentral is disabled. Note that the value of 'true' will be effective only if the WLAN is configured on a REAP.")


class _CLWlanPolicyIPv4AclName_Type(SnmpAdminString):
    """Custom type cLWlanPolicyIPv4AclName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CLWlanPolicyIPv4AclName_Type.__name__ = "SnmpAdminString"
_CLWlanPolicyIPv4AclName_Object = MibTableColumn
cLWlanPolicyIPv4AclName = _CLWlanPolicyIPv4AclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 11),
    _CLWlanPolicyIPv4AclName_Type()
)
cLWlanPolicyIPv4AclName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyIPv4AclName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyIPv4AclName.setDescription("This object specifies the IPV4 ACL Name for wlan.")


class _CLWlanPolicyIPv6AclName_Type(SnmpAdminString):
    """Custom type cLWlanPolicyIPv6AclName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanPolicyIPv6AclName_Type.__name__ = "SnmpAdminString"
_CLWlanPolicyIPv6AclName_Object = MibTableColumn
cLWlanPolicyIPv6AclName = _CLWlanPolicyIPv6AclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 12),
    _CLWlanPolicyIPv6AclName_Type()
)
cLWlanPolicyIPv6AclName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyIPv6AclName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyIPv6AclName.setDescription("This object specifies the IPV6 ACL Name for wlan.")


class _CLWlanPolicyL2AclName_Type(SnmpAdminString):
    """Custom type cLWlanPolicyL2AclName based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanPolicyL2AclName_Type.__name__ = "SnmpAdminString"
_CLWlanPolicyL2AclName_Object = MibTableColumn
cLWlanPolicyL2AclName = _CLWlanPolicyL2AclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 13),
    _CLWlanPolicyL2AclName_Type()
)
cLWlanPolicyL2AclName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyL2AclName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyL2AclName.setDescription("This object specifies the name of the L2ACL applied to this WLAN. If it is required to remove the ACL name for a WLAN, it should be set to 'none'.")


class _CLWlanPolicySessionTimeout_Type(Unsigned32):
    """Custom type cLWlanPolicySessionTimeout based on Unsigned32"""
    defaultValue = 1800

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(20, 86400),
    )


_CLWlanPolicySessionTimeout_Type.__name__ = "Unsigned32"
_CLWlanPolicySessionTimeout_Object = MibTableColumn
cLWlanPolicySessionTimeout = _CLWlanPolicySessionTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 14),
    _CLWlanPolicySessionTimeout_Type()
)
cLWlanPolicySessionTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicySessionTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicySessionTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cLWlanPolicySessionTimeout.setDescription("This object specifies the session timeout to be applied on client using a Policy.")


class _CLWlanPolicyUserIdleTimeout_Type(Unsigned32):
    """Custom type cLWlanPolicyUserIdleTimeout based on Unsigned32"""
    defaultValue = 300

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(15, 100000),
    )


_CLWlanPolicyUserIdleTimeout_Type.__name__ = "Unsigned32"
_CLWlanPolicyUserIdleTimeout_Object = MibTableColumn
cLWlanPolicyUserIdleTimeout = _CLWlanPolicyUserIdleTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 15),
    _CLWlanPolicyUserIdleTimeout_Type()
)
cLWlanPolicyUserIdleTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyUserIdleTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyUserIdleTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cLWlanPolicyUserIdleTimeout.setDescription("This object specifies the timeout value of user for a WLAN.")


class _CLWlanPolicyClientExclTimeout_Type(Unsigned32):
    """Custom type cLWlanPolicyClientExclTimeout based on Unsigned32"""
    defaultValue = 60

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CLWlanPolicyClientExclTimeout_Type.__name__ = "Unsigned32"
_CLWlanPolicyClientExclTimeout_Object = MibTableColumn
cLWlanPolicyClientExclTimeout = _CLWlanPolicyClientExclTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 16),
    _CLWlanPolicyClientExclTimeout_Type()
)
cLWlanPolicyClientExclTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyClientExclTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyClientExclTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cLWlanPolicyClientExclTimeout.setDescription("This object specifies the client exclusiontimeout value of user for a WLAN. Modifying the timeout to zero (0) means the client will be excluded indefinitely until it is manually removed from the exclusion list")


class _CLWlanPolicyNativeProfiling_Type(TruthValue):
    """Custom type cLWlanPolicyNativeProfiling based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyNativeProfiling_Type.__name__ = "TruthValue"
_CLWlanPolicyNativeProfiling_Object = MibTableColumn
cLWlanPolicyNativeProfiling = _CLWlanPolicyNativeProfiling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 17),
    _CLWlanPolicyNativeProfiling_Type()
)
cLWlanPolicyNativeProfiling.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyNativeProfiling.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyNativeProfiling.setDescription("This object specfies to enable or disable client device classification. A value of 'true' indicates native profiling is enabled. A value of 'false' indicates native profiling is disabled.")


class _CLWlanPolicySubscriberPolicyName_Type(SnmpAdminString):
    """Custom type cLWlanPolicySubscriberPolicyName based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanPolicySubscriberPolicyName_Type.__name__ = "SnmpAdminString"
_CLWlanPolicySubscriberPolicyName_Object = MibTableColumn
cLWlanPolicySubscriberPolicyName = _CLWlanPolicySubscriberPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 18),
    _CLWlanPolicySubscriberPolicyName_Type()
)
cLWlanPolicySubscriberPolicyName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicySubscriberPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicySubscriberPolicyName.setDescription("This object specifies a native profiling classification policy configured on the Wireless LAN Controller.")
_CLWlanPolicyHttpDeviceProfiling_Type = TruthValue
_CLWlanPolicyHttpDeviceProfiling_Object = MibTableColumn
cLWlanPolicyHttpDeviceProfiling = _CLWlanPolicyHttpDeviceProfiling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 19),
    _CLWlanPolicyHttpDeviceProfiling_Type()
)
cLWlanPolicyHttpDeviceProfiling.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyHttpDeviceProfiling.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyHttpDeviceProfiling.setDescription("This object specfies the client local profiling on a wlan. A value of 'true' indicates http device profiling is enabled. A value of 'false' indicate http device profiling is disabled.")
_CLWlanPolicyDHCPDeviceProfiling_Type = TruthValue
_CLWlanPolicyDHCPDeviceProfiling_Object = MibTableColumn
cLWlanPolicyDHCPDeviceProfiling = _CLWlanPolicyDHCPDeviceProfiling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 20),
    _CLWlanPolicyDHCPDeviceProfiling_Type()
)
cLWlanPolicyDHCPDeviceProfiling.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyDHCPDeviceProfiling.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyDHCPDeviceProfiling.setDescription("This object specfies the client dhcp profiling on a wlan. A value of 'true' indicates dhcp device profiling is enabled. A value of 'false' indicates dhcp device profiling is disabled.")


class _CLWlanPolicyNetflowIPv4InputMonitorName_Type(SnmpAdminString):
    """Custom type cLWlanPolicyNetflowIPv4InputMonitorName based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanPolicyNetflowIPv4InputMonitorName_Type.__name__ = "SnmpAdminString"
_CLWlanPolicyNetflowIPv4InputMonitorName_Object = MibTableColumn
cLWlanPolicyNetflowIPv4InputMonitorName = _CLWlanPolicyNetflowIPv4InputMonitorName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 21),
    _CLWlanPolicyNetflowIPv4InputMonitorName_Type()
)
cLWlanPolicyNetflowIPv4InputMonitorName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyNetflowIPv4InputMonitorName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cLWlanPolicyNetflowIPv4InputMonitorName.setDescription("This object specifies the input IPv4 Netflow Monitor name assigned to this WLAN. An empty string specifies no flow monitor is being associated to WLAN policy profile. An empty flow monitor name should be used to de-associate the monitor from the profile.")


class _CLWlanPolicyNetflowIPv4OutputMonitorName_Type(SnmpAdminString):
    """Custom type cLWlanPolicyNetflowIPv4OutputMonitorName based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanPolicyNetflowIPv4OutputMonitorName_Type.__name__ = "SnmpAdminString"
_CLWlanPolicyNetflowIPv4OutputMonitorName_Object = MibTableColumn
cLWlanPolicyNetflowIPv4OutputMonitorName = _CLWlanPolicyNetflowIPv4OutputMonitorName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 22),
    _CLWlanPolicyNetflowIPv4OutputMonitorName_Type()
)
cLWlanPolicyNetflowIPv4OutputMonitorName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyNetflowIPv4OutputMonitorName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cLWlanPolicyNetflowIPv4OutputMonitorName.setDescription("This object specifies the output IPv4 Netflow Monitor name assigned to this WLAN. An empty string specifies no flow monitor is being associated to WLAN policy profile. An empty flow monitor name should be used to de-associate the monitor from the profile.")


class _CLWlanPolicyNetflowIPv6InputMonitorName_Type(SnmpAdminString):
    """Custom type cLWlanPolicyNetflowIPv6InputMonitorName based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanPolicyNetflowIPv6InputMonitorName_Type.__name__ = "SnmpAdminString"
_CLWlanPolicyNetflowIPv6InputMonitorName_Object = MibTableColumn
cLWlanPolicyNetflowIPv6InputMonitorName = _CLWlanPolicyNetflowIPv6InputMonitorName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 23),
    _CLWlanPolicyNetflowIPv6InputMonitorName_Type()
)
cLWlanPolicyNetflowIPv6InputMonitorName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyNetflowIPv6InputMonitorName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cLWlanPolicyNetflowIPv6InputMonitorName.setDescription("This object specifies the input IPv6 Netflow Monitor name assigned to this WLAN. An empty string specifies no flow monitor is being associated to WLAN policy profile. An empty flow monitor name should be used to de-associate the monitor from the profile.")


class _CLWlanPolicyNetflowIPv6OutputMonitorName_Type(SnmpAdminString):
    """Custom type cLWlanPolicyNetflowIPv6OutputMonitorName based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanPolicyNetflowIPv6OutputMonitorName_Type.__name__ = "SnmpAdminString"
_CLWlanPolicyNetflowIPv6OutputMonitorName_Object = MibTableColumn
cLWlanPolicyNetflowIPv6OutputMonitorName = _CLWlanPolicyNetflowIPv6OutputMonitorName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 24),
    _CLWlanPolicyNetflowIPv6OutputMonitorName_Type()
)
cLWlanPolicyNetflowIPv6OutputMonitorName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyNetflowIPv6OutputMonitorName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cLWlanPolicyNetflowIPv6OutputMonitorName.setDescription("This object specifies the output IPv6 Netflow Monitor name assigned to this WLAN. An empty string specifies no flow monitor is being associated to WLAN policy profile. An empty flow monitor name should be used to de-associate the monitor from the profile.")


class _CLWlanPolicyQosPerSSIDInput_Type(SnmpAdminString):
    """Custom type cLWlanPolicyQosPerSSIDInput based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanPolicyQosPerSSIDInput_Type.__name__ = "SnmpAdminString"
_CLWlanPolicyQosPerSSIDInput_Object = MibTableColumn
cLWlanPolicyQosPerSSIDInput = _CLWlanPolicyQosPerSSIDInput_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 25),
    _CLWlanPolicyQosPerSSIDInput_Type()
)
cLWlanPolicyQosPerSSIDInput.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyQosPerSSIDInput.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyQosPerSSIDInput.setDescription("This object specifies the per ssid ingress service name.")


class _CLWlanPolicyQosPerSSIDOutput_Type(SnmpAdminString):
    """Custom type cLWlanPolicyQosPerSSIDOutput based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanPolicyQosPerSSIDOutput_Type.__name__ = "SnmpAdminString"
_CLWlanPolicyQosPerSSIDOutput_Object = MibTableColumn
cLWlanPolicyQosPerSSIDOutput = _CLWlanPolicyQosPerSSIDOutput_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 26),
    _CLWlanPolicyQosPerSSIDOutput_Type()
)
cLWlanPolicyQosPerSSIDOutput.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyQosPerSSIDOutput.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyQosPerSSIDOutput.setDescription("This object specifies the per ssid egress service name.")


class _CLWlanPolicyQosPerBSSIDInput_Type(SnmpAdminString):
    """Custom type cLWlanPolicyQosPerBSSIDInput based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanPolicyQosPerBSSIDInput_Type.__name__ = "SnmpAdminString"
_CLWlanPolicyQosPerBSSIDInput_Object = MibTableColumn
cLWlanPolicyQosPerBSSIDInput = _CLWlanPolicyQosPerBSSIDInput_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 27),
    _CLWlanPolicyQosPerBSSIDInput_Type()
)
cLWlanPolicyQosPerBSSIDInput.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyQosPerBSSIDInput.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyQosPerBSSIDInput.setDescription("This object specifies the per client ingress service name.")


class _CLWlanPolicyQosPerBSSIDOutput_Type(SnmpAdminString):
    """Custom type cLWlanPolicyQosPerBSSIDOutput based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanPolicyQosPerBSSIDOutput_Type.__name__ = "SnmpAdminString"
_CLWlanPolicyQosPerBSSIDOutput_Object = MibTableColumn
cLWlanPolicyQosPerBSSIDOutput = _CLWlanPolicyQosPerBSSIDOutput_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 28),
    _CLWlanPolicyQosPerBSSIDOutput_Type()
)
cLWlanPolicyQosPerBSSIDOutput.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyQosPerBSSIDOutput.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyQosPerBSSIDOutput.setDescription("This object specifies the per client egress service name.")


class _CLWlanPolicyBlacklistTimeout_Type(Unsigned32):
    """Custom type cLWlanPolicyBlacklistTimeout based on Unsigned32"""
    defaultValue = 60

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CLWlanPolicyBlacklistTimeout_Type.__name__ = "Unsigned32"
_CLWlanPolicyBlacklistTimeout_Object = MibTableColumn
cLWlanPolicyBlacklistTimeout = _CLWlanPolicyBlacklistTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 29),
    _CLWlanPolicyBlacklistTimeout_Type()
)
cLWlanPolicyBlacklistTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyBlacklistTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyBlacklistTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cLWlanPolicyBlacklistTimeout.setDescription("This object specifies the timeout for blacklisted Mobile Stations after which the mobile station will be automatically de-authenticated. Mobile Station are blacklisted by MAC address and their status can be obtained from bsnMobileStationStatus. A timeout setting of 0 indicates no blacklist timeout is set and administrative control ( bsnMobileStationDeleteAction ) is required to deauthenticate the station.")


class _CLWlanPolicyBlacklistingCapability_Type(TruthValue):
    """Custom type cLWlanPolicyBlacklistingCapability based on TruthValue"""
    defaultValue = 1


_CLWlanPolicyBlacklistingCapability_Type.__name__ = "TruthValue"
_CLWlanPolicyBlacklistingCapability_Object = MibTableColumn
cLWlanPolicyBlacklistingCapability = _CLWlanPolicyBlacklistingCapability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 30),
    _CLWlanPolicyBlacklistingCapability_Type()
)
cLWlanPolicyBlacklistingCapability.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyBlacklistingCapability.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyBlacklistingCapability.setDescription("This object specifies that one can enable or disable the client backlisting feature for a WLAN. A value of 'true' indicates that the clients can be blacklisted by the controller in case of repetitive auth failure and other reasons like it. A value of 'false' indicates that the clients cannot be blacklisted by the controller. The blacklist timeout value will only be effective if this feature is turned on.")


class _CLWlanPolicyDhcpRequired_Type(Integer32):
    """Custom type cLWlanPolicyDhcpRequired based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("disable", 0),
          ("enable", 1))
    )


_CLWlanPolicyDhcpRequired_Type.__name__ = "Integer32"
_CLWlanPolicyDhcpRequired_Object = MibTableColumn
cLWlanPolicyDhcpRequired = _CLWlanPolicyDhcpRequired_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 31),
    _CLWlanPolicyDhcpRequired_Type()
)
cLWlanPolicyDhcpRequired.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyDhcpRequired.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyDhcpRequired.setDescription("This object specifies the DHCP requirement for all clients on this WLAN.")
_CLWlanPolicyDhcpServerIpAddress_Type = IpAddress
_CLWlanPolicyDhcpServerIpAddress_Object = MibTableColumn
cLWlanPolicyDhcpServerIpAddress = _CLWlanPolicyDhcpServerIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 32),
    _CLWlanPolicyDhcpServerIpAddress_Type()
)
cLWlanPolicyDhcpServerIpAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyDhcpServerIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyDhcpServerIpAddress.setDescription("This object specifies the IP Address of the DHCP Server. Make it 0.0.0.0 or 0:0:0:0:0:0:0:0 to disable DHCP Relay. Any value other than 0.0.0.0 or 0:0:0:0:0:0:0:0 it will be assumed that DHCP Relay is turned on.")


class _CLWlanPolicyAaaOverride_Type(TruthValue):
    """Custom type cLWlanPolicyAaaOverride based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyAaaOverride_Type.__name__ = "TruthValue"
_CLWlanPolicyAaaOverride_Object = MibTableColumn
cLWlanPolicyAaaOverride = _CLWlanPolicyAaaOverride_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 33),
    _CLWlanPolicyAaaOverride_Type()
)
cLWlanPolicyAaaOverride.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyAaaOverride.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyAaaOverride.setDescription("This object specifies to set when aaa override is enabled. A value of 'true' indicates aaa override is enabled. A value of 'false' indicates aaa override is disabled.")


class _CLWlanPolicyNac_Type(TruthValue):
    """Custom type cLWlanPolicyNac based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyNac_Type.__name__ = "TruthValue"
_CLWlanPolicyNac_Object = MibTableColumn
cLWlanPolicyNac = _CLWlanPolicyNac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 34),
    _CLWlanPolicyNac_Type()
)
cLWlanPolicyNac.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyNac.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyNac.setDescription("This object specifies to enabling/disabling NAC.")


class _CLWlanPolicyStatus_Type(TruthValue):
    """Custom type cLWlanPolicyStatus based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyStatus_Type.__name__ = "TruthValue"
_CLWlanPolicyStatus_Object = MibTableColumn
cLWlanPolicyStatus = _CLWlanPolicyStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 35),
    _CLWlanPolicyStatus_Type()
)
cLWlanPolicyStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyStatus.setDescription("This object specifies whether the policy profile is shutdown or active. A value of 'true' indicates Wlan policy is active. A value of 'false' indicates Wlan policy is shutdown.")


class _CLWlanPolicyRadiusHttpProfiling_Type(TruthValue):
    """Custom type cLWlanPolicyRadiusHttpProfiling based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyRadiusHttpProfiling_Type.__name__ = "TruthValue"
_CLWlanPolicyRadiusHttpProfiling_Object = MibTableColumn
cLWlanPolicyRadiusHttpProfiling = _CLWlanPolicyRadiusHttpProfiling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 36),
    _CLWlanPolicyRadiusHttpProfiling_Type()
)
cLWlanPolicyRadiusHttpProfiling.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyRadiusHttpProfiling.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyRadiusHttpProfiling.setDescription("This object specifies the Radius http profiling.")


class _CLWlanPolicyUserIdleThreshold_Type(Unsigned32):
    """Custom type cLWlanPolicyUserIdleThreshold based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CLWlanPolicyUserIdleThreshold_Type.__name__ = "Unsigned32"
_CLWlanPolicyUserIdleThreshold_Object = MibTableColumn
cLWlanPolicyUserIdleThreshold = _CLWlanPolicyUserIdleThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 37),
    _CLWlanPolicyUserIdleThreshold_Type()
)
cLWlanPolicyUserIdleThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyUserIdleThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyUserIdleThreshold.setUnits("bytes")
if mibBuilder.loadTexts:
    cLWlanPolicyUserIdleThreshold.setDescription("This object specifies a threshold triggered timeout where if a client has not sent a threshold quota of data within the specified user idle timeout, the client is considered to be inactive and is deauthenticated. If the data sent by the client is more than the threshold quota specified within the user idle timeout, the client is considered to be active and the controller refreshes for another timeout period. If the threshold quota is exhausted within the timeout period, the timeout period is refreshed.")


class _CLWlanPolicyQosFastlane_Type(Integer32):
    """Custom type cLWlanPolicyQosFastlane based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("disable", 0),
          ("enterprise", 1),
          ("voice", 2),
          ("guest", 3),
          ("fastlane", 4))
    )


_CLWlanPolicyQosFastlane_Type.__name__ = "Integer32"
_CLWlanPolicyQosFastlane_Object = MibTableColumn
cLWlanPolicyQosFastlane = _CLWlanPolicyQosFastlane_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 38),
    _CLWlanPolicyQosFastlane_Type()
)
cLWlanPolicyQosFastlane.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyQosFastlane.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyQosFastlane.setDescription("This object specifies the user to enable or disable Auto Qos mode in wireless policy profile. disable - Disable of AutoQos Wireless Enterprise Policy. enterprise - Enable AutoQos Wireless Enterprise Policy. voice - Enabling Auto QoS Voice will enable call-snooping. guest - Enable AutoQos Wireless Guest Policy. fastlane - Enable AutoQos Wireless Fastlane Policy")


class _CLWlanPolicyDHCPOption82Ascii_Type(TruthValue):
    """Custom type cLWlanPolicyDHCPOption82Ascii based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyDHCPOption82Ascii_Type.__name__ = "TruthValue"
_CLWlanPolicyDHCPOption82Ascii_Object = MibTableColumn
cLWlanPolicyDHCPOption82Ascii = _CLWlanPolicyDHCPOption82Ascii_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 39),
    _CLWlanPolicyDHCPOption82Ascii_Type()
)
cLWlanPolicyDHCPOption82Ascii.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyDHCPOption82Ascii.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyDHCPOption82Ascii.setDescription("This object specifies the DHCP Option82 Ascii option. A value of 'true' enable DHCP 82 Ascii option. A value of 'false' disable DHCP 82 Ascii option.")


class _CLWlanPolicyDHCPOption82Rid_Type(TruthValue):
    """Custom type cLWlanPolicyDHCPOption82Rid based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyDHCPOption82Rid_Type.__name__ = "TruthValue"
_CLWlanPolicyDHCPOption82Rid_Object = MibTableColumn
cLWlanPolicyDHCPOption82Rid = _CLWlanPolicyDHCPOption82Rid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 40),
    _CLWlanPolicyDHCPOption82Rid_Type()
)
cLWlanPolicyDHCPOption82Rid.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyDHCPOption82Rid.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyDHCPOption82Rid.setDescription("This object specifies the DHCP Option82 Rid option. A value of 'true' enable DHCP 82 option RID. A value of 'false' disable DHCP 82 option RID.")


class _CLWlanPolicyDHCPOption82Enable_Type(TruthValue):
    """Custom type cLWlanPolicyDHCPOption82Enable based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyDHCPOption82Enable_Type.__name__ = "TruthValue"
_CLWlanPolicyDHCPOption82Enable_Object = MibTableColumn
cLWlanPolicyDHCPOption82Enable = _CLWlanPolicyDHCPOption82Enable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 41),
    _CLWlanPolicyDHCPOption82Enable_Type()
)
cLWlanPolicyDHCPOption82Enable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyDHCPOption82Enable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyDHCPOption82Enable.setDescription("This object specifies the DHCP Option82 state. A value of 'true' enable DHCP 82 option . A value of 'false' disable DHCP 82 option.")


class _CLWlanPolicyDHCPOption82Apmac_Type(TruthValue):
    """Custom type cLWlanPolicyDHCPOption82Apmac based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyDHCPOption82Apmac_Type.__name__ = "TruthValue"
_CLWlanPolicyDHCPOption82Apmac_Object = MibTableColumn
cLWlanPolicyDHCPOption82Apmac = _CLWlanPolicyDHCPOption82Apmac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 42),
    _CLWlanPolicyDHCPOption82Apmac_Type()
)
cLWlanPolicyDHCPOption82Apmac.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyDHCPOption82Apmac.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyDHCPOption82Apmac.setDescription("This object specifies the DHCP Option82 format Ap mac option. A value of 'true' enable DHCP 82 option based on AP radio mac. A value of 'false' disable DHCP 82 option based on AP radio mac.")


class _CLWlanPolicyDHCPOption82Apethmac_Type(TruthValue):
    """Custom type cLWlanPolicyDHCPOption82Apethmac based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyDHCPOption82Apethmac_Type.__name__ = "TruthValue"
_CLWlanPolicyDHCPOption82Apethmac_Object = MibTableColumn
cLWlanPolicyDHCPOption82Apethmac = _CLWlanPolicyDHCPOption82Apethmac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 43),
    _CLWlanPolicyDHCPOption82Apethmac_Type()
)
cLWlanPolicyDHCPOption82Apethmac.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyDHCPOption82Apethmac.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyDHCPOption82Apethmac.setDescription("This object specifies the DHCP Option82 format Ap ethmac option. A value of 'true' enable DHCP 82 option based on AP eth mac. A value of 'false' disable DHCP 82 option based on AP eth mac.")


class _CLWlanPolicyDHCPOption82Apname_Type(TruthValue):
    """Custom type cLWlanPolicyDHCPOption82Apname based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyDHCPOption82Apname_Type.__name__ = "TruthValue"
_CLWlanPolicyDHCPOption82Apname_Object = MibTableColumn
cLWlanPolicyDHCPOption82Apname = _CLWlanPolicyDHCPOption82Apname_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 44),
    _CLWlanPolicyDHCPOption82Apname_Type()
)
cLWlanPolicyDHCPOption82Apname.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyDHCPOption82Apname.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyDHCPOption82Apname.setDescription("This object specifies the DHCP Option82 format Ap name option. A value of 'true' enable DHCP 82 option based on AP name. A value of 'false' disable DHCP 82 option based on AP name.")


class _CLWlanPolicyDHCPOption82Policytag_Type(TruthValue):
    """Custom type cLWlanPolicyDHCPOption82Policytag based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyDHCPOption82Policytag_Type.__name__ = "TruthValue"
_CLWlanPolicyDHCPOption82Policytag_Object = MibTableColumn
cLWlanPolicyDHCPOption82Policytag = _CLWlanPolicyDHCPOption82Policytag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 45),
    _CLWlanPolicyDHCPOption82Policytag_Type()
)
cLWlanPolicyDHCPOption82Policytag.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyDHCPOption82Policytag.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyDHCPOption82Policytag.setDescription("This object specifies the DHCP Option82 format Policy tag option A value of 'true' enable DHCP 82 option based on policy tag. A value of 'false' disable DHCP 82 option based on policy tag.")


class _CLWlanPolicyDHCPOption82Aplocation_Type(TruthValue):
    """Custom type cLWlanPolicyDHCPOption82Aplocation based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyDHCPOption82Aplocation_Type.__name__ = "TruthValue"
_CLWlanPolicyDHCPOption82Aplocation_Object = MibTableColumn
cLWlanPolicyDHCPOption82Aplocation = _CLWlanPolicyDHCPOption82Aplocation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 46),
    _CLWlanPolicyDHCPOption82Aplocation_Type()
)
cLWlanPolicyDHCPOption82Aplocation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyDHCPOption82Aplocation.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyDHCPOption82Aplocation.setDescription("This specifies represents the DHCP Option82 format Ap location option A value of 'true' enable DHCP 82 option based on Ap Location. A value of 'false' disable DHCP 82 option based on Ap Location.")


class _CLWlanPolicyDHCPOption82Vlanid_Type(TruthValue):
    """Custom type cLWlanPolicyDHCPOption82Vlanid based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyDHCPOption82Vlanid_Type.__name__ = "TruthValue"
_CLWlanPolicyDHCPOption82Vlanid_Object = MibTableColumn
cLWlanPolicyDHCPOption82Vlanid = _CLWlanPolicyDHCPOption82Vlanid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 47),
    _CLWlanPolicyDHCPOption82Vlanid_Type()
)
cLWlanPolicyDHCPOption82Vlanid.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyDHCPOption82Vlanid.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyDHCPOption82Vlanid.setDescription("This object specifies the DHCP Option82 format Vlan_id option. A value of 'true' enable DHCP 82 option based on vlanid A value of 'false' disable DHCP 82 option based on vlanid.")


class _CLWlanPolicyDHCPOption82Ssid_Type(TruthValue):
    """Custom type cLWlanPolicyDHCPOption82Ssid based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyDHCPOption82Ssid_Type.__name__ = "TruthValue"
_CLWlanPolicyDHCPOption82Ssid_Object = MibTableColumn
cLWlanPolicyDHCPOption82Ssid = _CLWlanPolicyDHCPOption82Ssid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 48),
    _CLWlanPolicyDHCPOption82Ssid_Type()
)
cLWlanPolicyDHCPOption82Ssid.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyDHCPOption82Ssid.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyDHCPOption82Ssid.setDescription("This object specifies the DHCP Option82 format SSID option. A value of 'true' enable DHCP 82 option based on ssid. A value of 'false' disable DHCP 82 option based on ssid. Folowing are the combination for dhcp option82 format- AP MAC alone AP ethernet MAC alone SSID alone Policy tag alone AP location alone AP name and SSID together AP MAC and Vlan-ID together AP name and Vlan-ID together Ethernet MAC and SSID together.")


class _CLWlanPolicySplitMacAcl_Type(SnmpAdminString):
    """Custom type cLWlanPolicySplitMacAcl based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 33),
    )


_CLWlanPolicySplitMacAcl_Type.__name__ = "SnmpAdminString"
_CLWlanPolicySplitMacAcl_Object = MibTableColumn
cLWlanPolicySplitMacAcl = _CLWlanPolicySplitMacAcl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 49),
    _CLWlanPolicySplitMacAcl_Type()
)
cLWlanPolicySplitMacAcl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicySplitMacAcl.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicySplitMacAcl.setDescription("This object specifies the ACL name for the split tunnel.")


class _CLWlanPolicyVlanCentralSwitching_Type(TruthValue):
    """Custom type cLWlanPolicyVlanCentralSwitching based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyVlanCentralSwitching_Type.__name__ = "TruthValue"
_CLWlanPolicyVlanCentralSwitching_Object = MibTableColumn
cLWlanPolicyVlanCentralSwitching = _CLWlanPolicyVlanCentralSwitching_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 50),
    _CLWlanPolicyVlanCentralSwitching_Type()
)
cLWlanPolicyVlanCentralSwitching.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyVlanCentralSwitching.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyVlanCentralSwitching.setDescription("This object specifies whether switching will be local or central when the flag is set. A value of 'true' enable vlan based central switching. A value of 'false' disable vlan based central switching.")


class _CLWlanPolicyPassiveClient_Type(TruthValue):
    """Custom type cLWlanPolicyPassiveClient based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyPassiveClient_Type.__name__ = "TruthValue"
_CLWlanPolicyPassiveClient_Object = MibTableColumn
cLWlanPolicyPassiveClient = _CLWlanPolicyPassiveClient_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 54),
    _CLWlanPolicyPassiveClient_Type()
)
cLWlanPolicyPassiveClient.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyPassiveClient.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyPassiveClient.setDescription("This object specifies whether passive-client support is enabled or not on a policy.")


class _CLWlanPolicyNBARProtocolDiscovery_Type(TruthValue):
    """Custom type cLWlanPolicyNBARProtocolDiscovery based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyNBARProtocolDiscovery_Type.__name__ = "TruthValue"
_CLWlanPolicyNBARProtocolDiscovery_Object = MibTableColumn
cLWlanPolicyNBARProtocolDiscovery = _CLWlanPolicyNBARProtocolDiscovery_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 55),
    _CLWlanPolicyNBARProtocolDiscovery_Type()
)
cLWlanPolicyNBARProtocolDiscovery.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyNBARProtocolDiscovery.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyNBARProtocolDiscovery.setDescription("This object allows the user to enable or disable NBAR Protocol discovery for a wlan. A value of 'true' indicates NBAR protocol discovery is active, A value of 'false' indicates NBAR protocol discovery is disabled.")


class _CLWlanPolicyStaticIPMobility_Type(TruthValue):
    """Custom type cLWlanPolicyStaticIPMobility based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyStaticIPMobility_Type.__name__ = "TruthValue"
_CLWlanPolicyStaticIPMobility_Object = MibTableColumn
cLWlanPolicyStaticIPMobility = _CLWlanPolicyStaticIPMobility_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 56),
    _CLWlanPolicyStaticIPMobility_Type()
)
cLWlanPolicyStaticIPMobility.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyStaticIPMobility.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyStaticIPMobility.setDescription("This object specifies whether static ip mobility support is enabled or not on a policy.")


class _ClWlanPolicyMobilityAnchor_Type(TruthValue):
    """Custom type clWlanPolicyMobilityAnchor based on TruthValue"""
    defaultValue = 2


_ClWlanPolicyMobilityAnchor_Type.__name__ = "TruthValue"
_ClWlanPolicyMobilityAnchor_Object = MibTableColumn
clWlanPolicyMobilityAnchor = _ClWlanPolicyMobilityAnchor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 57),
    _ClWlanPolicyMobilityAnchor_Type()
)
clWlanPolicyMobilityAnchor.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clWlanPolicyMobilityAnchor.setStatus("current")
if mibBuilder.loadTexts:
    clWlanPolicyMobilityAnchor.setDescription("This object specifies the user to enable or disable mobility anchor for a policy profile. A value of 'true' indicates mobility anchor is active. A Value of 'false' indicates mobility anchor is disabled.")


class _CLWlanPolicyBroadcastTagging_Type(TruthValue):
    """Custom type cLWlanPolicyBroadcastTagging based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyBroadcastTagging_Type.__name__ = "TruthValue"
_CLWlanPolicyBroadcastTagging_Object = MibTableColumn
cLWlanPolicyBroadcastTagging = _CLWlanPolicyBroadcastTagging_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 58),
    _CLWlanPolicyBroadcastTagging_Type()
)
cLWlanPolicyBroadcastTagging.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyBroadcastTagging.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyBroadcastTagging.setDescription("This object specifies to set when broadcast tagging is enabled. A value of 'true' indicates broadcast tagging is enabled. A value of 'false' indicates broadcast tagging is disabled.")


class _CLWlanPolicyWgbVlan_Type(TruthValue):
    """Custom type cLWlanPolicyWgbVlan based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyWgbVlan_Type.__name__ = "TruthValue"
_CLWlanPolicyWgbVlan_Object = MibTableColumn
cLWlanPolicyWgbVlan = _CLWlanPolicyWgbVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 59),
    _CLWlanPolicyWgbVlan_Type()
)
cLWlanPolicyWgbVlan.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyWgbVlan.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyWgbVlan.setDescription("This object specifies to enabling/disabling Client VLAN. A value of 'true' indicates Client Vlan is enabled. A value of 'false' indicates Client Vlan is disabled.")


class _CLWlanPolicyReanchorClassmap_Type(SnmpAdminString):
    """Custom type cLWlanPolicyReanchorClassmap based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanPolicyReanchorClassmap_Type.__name__ = "SnmpAdminString"
_CLWlanPolicyReanchorClassmap_Object = MibTableColumn
cLWlanPolicyReanchorClassmap = _CLWlanPolicyReanchorClassmap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 60),
    _CLWlanPolicyReanchorClassmap_Type()
)
cLWlanPolicyReanchorClassmap.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyReanchorClassmap.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyReanchorClassmap.setDescription("This object specifies the classmap containing the real-time protocols, identified by AVC, to monitor to decide whether a wireless client has to be reanchored to its foreign WLC.")


class _CLWlanUmbrellaParamMapName_Type(SnmpAdminString):
    """Custom type cLWlanUmbrellaParamMapName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanUmbrellaParamMapName_Type.__name__ = "SnmpAdminString"
_CLWlanUmbrellaParamMapName_Object = MibTableColumn
cLWlanUmbrellaParamMapName = _CLWlanUmbrellaParamMapName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 61),
    _CLWlanUmbrellaParamMapName_Type()
)
cLWlanUmbrellaParamMapName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanUmbrellaParamMapName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanUmbrellaParamMapName.setDescription("This object specifies a the umbrella parameter map name configured on the Wireless LAN Controller.")


class _CLWlanPolicyAccountingList_Type(SnmpAdminString):
    """Custom type cLWlanPolicyAccountingList based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanPolicyAccountingList_Type.__name__ = "SnmpAdminString"
_CLWlanPolicyAccountingList_Object = MibTableColumn
cLWlanPolicyAccountingList = _CLWlanPolicyAccountingList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 62),
    _CLWlanPolicyAccountingList_Type()
)
cLWlanPolicyAccountingList.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyAccountingList.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyAccountingList.setDescription("This object specifies the Accounting List for Policy Profile.")


class _CLWlanPolicyAAAPolicyName_Type(SnmpAdminString):
    """Custom type cLWlanPolicyAAAPolicyName based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanPolicyAAAPolicyName_Type.__name__ = "SnmpAdminString"
_CLWlanPolicyAAAPolicyName_Object = MibTableColumn
cLWlanPolicyAAAPolicyName = _CLWlanPolicyAAAPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 63),
    _CLWlanPolicyAAAPolicyName_Type()
)
cLWlanPolicyAAAPolicyName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyAAAPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyAAAPolicyName.setDescription("This object specifies the Wireless AAA Policy Name")


class _CLWlanPolicyQosCallSnooping_Type(TruthValue):
    """Custom type cLWlanPolicyQosCallSnooping based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyQosCallSnooping_Type.__name__ = "TruthValue"
_CLWlanPolicyQosCallSnooping_Object = MibTableColumn
cLWlanPolicyQosCallSnooping = _CLWlanPolicyQosCallSnooping_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 64),
    _CLWlanPolicyQosCallSnooping_Type()
)
cLWlanPolicyQosCallSnooping.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyQosCallSnooping.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyQosCallSnooping.setDescription("This object specifies if QoS call snooping is enabled A value of 'true' indicates call snoop is enabled. A value of 'false' indicates call snoop is disabled.")


class _CLWlanPolicyDefaultSgt_Type(Unsigned32):
    """Custom type cLWlanPolicyDefaultSgt based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2, 65519),
    )


_CLWlanPolicyDefaultSgt_Type.__name__ = "Unsigned32"
_CLWlanPolicyDefaultSgt_Object = MibTableColumn
cLWlanPolicyDefaultSgt = _CLWlanPolicyDefaultSgt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 65),
    _CLWlanPolicyDefaultSgt_Type()
)
cLWlanPolicyDefaultSgt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyDefaultSgt.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyDefaultSgt.setDescription("This object specifies the default security group tag.")


class _CLWlanPolicyInlineTagging_Type(TruthValue):
    """Custom type cLWlanPolicyInlineTagging based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyInlineTagging_Type.__name__ = "TruthValue"
_CLWlanPolicyInlineTagging_Object = MibTableColumn
cLWlanPolicyInlineTagging = _CLWlanPolicyInlineTagging_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 66),
    _CLWlanPolicyInlineTagging_Type()
)
cLWlanPolicyInlineTagging.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyInlineTagging.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyInlineTagging.setDescription("This object specifies whether inline tagging flag is enabled on a particular policy profile. A value of 'true' indicates inline tagging is enabled. A value of 'false' indicates inline tagging is disabled.")


class _CLWlanPolicySgaclEnforcement_Type(TruthValue):
    """Custom type cLWlanPolicySgaclEnforcement based on TruthValue"""
    defaultValue = 2


_CLWlanPolicySgaclEnforcement_Type.__name__ = "TruthValue"
_CLWlanPolicySgaclEnforcement_Object = MibTableColumn
cLWlanPolicySgaclEnforcement = _CLWlanPolicySgaclEnforcement_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 67),
    _CLWlanPolicySgaclEnforcement_Type()
)
cLWlanPolicySgaclEnforcement.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicySgaclEnforcement.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicySgaclEnforcement.setDescription("This object specifies the security group access control lists enforcement for a policy profile")


class _CLWlanPolicyMdnsPolicy_Type(SnmpAdminString):
    """Custom type cLWlanPolicyMdnsPolicy based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanPolicyMdnsPolicy_Type.__name__ = "SnmpAdminString"
_CLWlanPolicyMdnsPolicy_Object = MibTableColumn
cLWlanPolicyMdnsPolicy = _CLWlanPolicyMdnsPolicy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 68),
    _CLWlanPolicyMdnsPolicy_Type()
)
cLWlanPolicyMdnsPolicy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyMdnsPolicy.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyMdnsPolicy.setDescription("This object specifies the mDNS service policy configured under WLAN policy.")


class _CLWlanPolicyHotspotAnqpServer_Type(SnmpAdminString):
    """Custom type cLWlanPolicyHotspotAnqpServer based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CLWlanPolicyHotspotAnqpServer_Type.__name__ = "SnmpAdminString"
_CLWlanPolicyHotspotAnqpServer_Object = MibTableColumn
cLWlanPolicyHotspotAnqpServer = _CLWlanPolicyHotspotAnqpServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 69),
    _CLWlanPolicyHotspotAnqpServer_Type()
)
cLWlanPolicyHotspotAnqpServer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyHotspotAnqpServer.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyHotspotAnqpServer.setDescription("This object specifies the Hotspot 2.0 ANQP Server")


class _CLWlanPolicyNacType_Type(Integer32):
    """Custom type cLWlanPolicyNacType based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("radius", 0),
          ("xwf", 1))
    )


_CLWlanPolicyNacType_Type.__name__ = "Integer32"
_CLWlanPolicyNacType_Object = MibTableColumn
cLWlanPolicyNacType = _CLWlanPolicyNacType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 70),
    _CLWlanPolicyNacType_Type()
)
cLWlanPolicyNacType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyNacType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cLWlanPolicyNacType.setDescription("This object specifies the type of NAC configured radius - Identity Service Engine NAC configured xwf - Express Wi-Fi NAC configured.")


class _CLWlanPolicyARPProxy_Type(TruthValue):
    """Custom type cLWlanPolicyARPProxy based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyARPProxy_Type.__name__ = "TruthValue"
_CLWlanPolicyARPProxy_Object = MibTableColumn
cLWlanPolicyARPProxy = _CLWlanPolicyARPProxy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 71),
    _CLWlanPolicyARPProxy_Type()
)
cLWlanPolicyARPProxy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyARPProxy.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyARPProxy.setDescription("This object specifies whether ARP proxy is enabled on a particular policy profile. A value of 'true' indicates ARP proxy is enabled. A value of 'false' indicates ARP proxy is disabled.")


class _CLWlanPolicyIPv6proxy_Type(Integer32):
    """Custom type cLWlanPolicyIPv6proxy based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noproxy", 1),
          ("dadproxy", 2),
          ("fullproxy", 3))
    )


_CLWlanPolicyIPv6proxy_Type.__name__ = "Integer32"
_CLWlanPolicyIPv6proxy_Object = MibTableColumn
cLWlanPolicyIPv6proxy = _CLWlanPolicyIPv6proxy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 72),
    _CLWlanPolicyIPv6proxy_Type()
)
cLWlanPolicyIPv6proxy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyIPv6proxy.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyIPv6proxy.setDescription("This object specifies the type of IPV6 proxy mode configured noproxy - no ipv6 proxy configured dadproxy - DAD proxy is configured. fullproxy - DAD and ND proxy is configured. ")


class _CLWlanPolicyMulticastFilter_Type(TruthValue):
    """Custom type cLWlanPolicyMulticastFilter based on TruthValue"""
    defaultValue = 1


_CLWlanPolicyMulticastFilter_Type.__name__ = "TruthValue"
_CLWlanPolicyMulticastFilter_Object = MibTableColumn
cLWlanPolicyMulticastFilter = _CLWlanPolicyMulticastFilter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 73),
    _CLWlanPolicyMulticastFilter_Type()
)
cLWlanPolicyMulticastFilter.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyMulticastFilter.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyMulticastFilter.setDescription("This object specifies whether multicast filter is enabled on a particular policy profile. A value of 'true' indicates multicast filter is enabled. A value of 'false' indicates multicast filter is disabled.")


class _CLWlanPolicyQBSSLoad_Type(TruthValue):
    """Custom type cLWlanPolicyQBSSLoad based on TruthValue"""
    defaultValue = 1


_CLWlanPolicyQBSSLoad_Type.__name__ = "TruthValue"
_CLWlanPolicyQBSSLoad_Object = MibTableColumn
cLWlanPolicyQBSSLoad = _CLWlanPolicyQBSSLoad_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 74),
    _CLWlanPolicyQBSSLoad_Type()
)
cLWlanPolicyQBSSLoad.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyQBSSLoad.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyQBSSLoad.setDescription("This object specifies whether QBSSload is enabled on a particular policy profile. A value of 'true' indicates QBSSload is enabled. A value of 'false' indicates QBSSload is disabled.")


class _CLWlanPolicyL3Access_Type(TruthValue):
    """Custom type cLWlanPolicyL3Access based on TruthValue"""
    defaultValue = 2


_CLWlanPolicyL3Access_Type.__name__ = "TruthValue"
_CLWlanPolicyL3Access_Object = MibTableColumn
cLWlanPolicyL3Access = _CLWlanPolicyL3Access_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 1, 1, 75),
    _CLWlanPolicyL3Access_Type()
)
cLWlanPolicyL3Access.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyL3Access.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyL3Access.setDescription("This object specifies whether Layer-3 access is enabled on a particular policy profile. A value of 'true' indicates Layer-3 Access is enabled. A value of 'false' indicates Layer-3 Access is disabled.")
_CLWlanPolicyATFPolicyNameConfigTable_Object = MibTable
cLWlanPolicyATFPolicyNameConfigTable = _CLWlanPolicyATFPolicyNameConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cLWlanPolicyATFPolicyNameConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyATFPolicyNameConfigTable.setDescription("This table represents the ATF policy name configuration for 2.4ghz and 5ghz radio interface based on band id.")
_CLWlanPolicyATFPolicyNameConfigEntry_Object = MibTableRow
cLWlanPolicyATFPolicyNameConfigEntry = _CLWlanPolicyATFPolicyNameConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 2, 1)
)
cLWlanPolicyATFPolicyNameConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanWlanPolicyName"),
    (0, "CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyBandId"),
)
if mibBuilder.loadTexts:
    cLWlanPolicyATFPolicyNameConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyATFPolicyNameConfigEntry.setDescription("An entry into the cLWlanPolicyATFPolicyNameTable represents ATF policy name for 2.4ghz and 5ghz based on band id corresponding to WLAN policy. Entries can be added/deleted by explicit management actions by NMS or by user console.")


class _CLWlanPolicyBandId_Type(Unsigned32):
    """Custom type cLWlanPolicyBandId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1),
    )


_CLWlanPolicyBandId_Type.__name__ = "Unsigned32"
_CLWlanPolicyBandId_Object = MibTableColumn
cLWlanPolicyBandId = _CLWlanPolicyBandId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 2, 1, 1),
    _CLWlanPolicyBandId_Type()
)
cLWlanPolicyBandId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLWlanPolicyBandId.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyBandId.setDescription("This object uniquely identifies the ATF policy name for 24ghz and 5ghz attached to the policy profile.")
_CLWlanPolicyATFRowStatus_Type = RowStatus
_CLWlanPolicyATFRowStatus_Object = MibTableColumn
cLWlanPolicyATFRowStatus = _CLWlanPolicyATFRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 2, 1, 2),
    _CLWlanPolicyATFRowStatus_Type()
)
cLWlanPolicyATFRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanPolicyATFRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyATFRowStatus.setDescription("This object specifies the row Status of the ATF policy map table.")


class _CLWlanPolicyATFPolicyName_Type(SnmpAdminString):
    """Custom type cLWlanPolicyATFPolicyName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CLWlanPolicyATFPolicyName_Type.__name__ = "SnmpAdminString"
_CLWlanPolicyATFPolicyName_Object = MibTableColumn
cLWlanPolicyATFPolicyName = _CLWlanPolicyATFPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 2, 1, 3),
    _CLWlanPolicyATFPolicyName_Type()
)
cLWlanPolicyATFPolicyName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyATFPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyATFPolicyName.setDescription("This object represents the AirTime Fairness policy name for 24ghz and 5ghz attached to the policy profile.")
_CLWlanAaaPolicyConfigTable_Object = MibTable
cLWlanAaaPolicyConfigTable = _CLWlanAaaPolicyConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cLWlanAaaPolicyConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanAaaPolicyConfigTable.setDescription("This table represents the WLAN AAA policy configuration.")
_CLWlanAaaPolicyConfigEntry_Object = MibTableRow
cLWlanAaaPolicyConfigEntry = _CLWlanAaaPolicyConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 3, 1)
)
cLWlanAaaPolicyConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanAaaPolicyName"),
)
if mibBuilder.loadTexts:
    cLWlanAaaPolicyConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanAaaPolicyConfigEntry.setDescription("Each entry in this table represents the WLAN AAA policy configuration.")


class _CLWlanAaaPolicyName_Type(SnmpAdminString):
    """Custom type cLWlanAaaPolicyName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CLWlanAaaPolicyName_Type.__name__ = "SnmpAdminString"
_CLWlanAaaPolicyName_Object = MibTableColumn
cLWlanAaaPolicyName = _CLWlanAaaPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 3, 1, 1),
    _CLWlanAaaPolicyName_Type()
)
cLWlanAaaPolicyName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLWlanAaaPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanAaaPolicyName.setDescription("This object specifies an AAA policy on a policy profile in a controller.")
_CLWlanAaaPolicyRowStatus_Type = RowStatus
_CLWlanAaaPolicyRowStatus_Object = MibTableColumn
cLWlanAaaPolicyRowStatus = _CLWlanAaaPolicyRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 3, 1, 2),
    _CLWlanAaaPolicyRowStatus_Type()
)
cLWlanAaaPolicyRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanAaaPolicyRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanAaaPolicyRowStatus.setDescription("This object specifies the status column for this row and used to create, modify and delete specific instances of rows in this table. This table supports modification of writable objects when the RowStatus is 'active'. The following objects are mandatory for successful creation of an entry: cLWlanAaaPolicyName.")


class _CLWlanAaaPolicyNasId1_Type(Integer32):
    """Custom type cLWlanAaaPolicyNasId1 based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12)
        )
    )
    namedValues = NamedValues(
        *(("notconfigured", 0),
          ("sysname", 1),
          ("sysip", 2),
          ("sysmac", 3),
          ("apip", 4),
          ("apname", 5),
          ("apmac", 6),
          ("apethmac", 7),
          ("appolicytag", 8),
          ("apsitetag", 9),
          ("ssid", 10),
          ("aplocation", 11),
          ("customstring", 12))
    )


_CLWlanAaaPolicyNasId1_Type.__name__ = "Integer32"
_CLWlanAaaPolicyNasId1_Object = MibTableColumn
cLWlanAaaPolicyNasId1 = _CLWlanAaaPolicyNasId1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 3, 1, 3),
    _CLWlanAaaPolicyNasId1_Type()
)
cLWlanAaaPolicyNasId1.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanAaaPolicyNasId1.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanAaaPolicyNasId1.setDescription("This object specifies the NasId option 1. notconfigured - Not Configured sysname - System Name sysip - System IP Address sysmac - System MAC Address apip - AP's IP Address apname - AP's Name apmac - AP's MAC Address apethmac - AP's Ethernet MAC Address appolicytag - AP's Policy Tag apsitetag - AP's Site Tag ssid - SSID Name aplocation - AP's Location customstring - Custom String .")


class _CLWlanAaaPolicyNasId2_Type(Integer32):
    """Custom type cLWlanAaaPolicyNasId2 based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12)
        )
    )
    namedValues = NamedValues(
        *(("notconfigured", 0),
          ("sysname", 1),
          ("sysip", 2),
          ("sysmac", 3),
          ("apip", 4),
          ("apname", 5),
          ("apmac", 6),
          ("apethmac", 7),
          ("appolicytag", 8),
          ("apsitetag", 9),
          ("ssid", 10),
          ("aplocation", 11),
          ("customstring", 12))
    )


_CLWlanAaaPolicyNasId2_Type.__name__ = "Integer32"
_CLWlanAaaPolicyNasId2_Object = MibTableColumn
cLWlanAaaPolicyNasId2 = _CLWlanAaaPolicyNasId2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 3, 1, 4),
    _CLWlanAaaPolicyNasId2_Type()
)
cLWlanAaaPolicyNasId2.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanAaaPolicyNasId2.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanAaaPolicyNasId2.setDescription("This object specifies the NasId option 2. notconfigured - Not Configured sysname - System Name sysip - System IP Address sysmac - System MAC Address apip - AP's IP Address apname - AP's Name apmac - AP's MAC Address apethmac - AP's Ethernet MAC Address appolicytag - AP's Policy Tag apsitetag - AP's Site Tag ssid - SSID Name aplocation - AP's Location customstring - Custom String .")


class _CLWlanAaaPolicyNasId3_Type(Integer32):
    """Custom type cLWlanAaaPolicyNasId3 based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12)
        )
    )
    namedValues = NamedValues(
        *(("notconfigured", 0),
          ("sysname", 1),
          ("sysip", 2),
          ("sysmac", 3),
          ("apip", 4),
          ("apname", 5),
          ("apmac", 6),
          ("apethmac", 7),
          ("appolicytag", 8),
          ("apsitetag", 9),
          ("ssid", 10),
          ("aplocation", 11),
          ("customstring", 12))
    )


_CLWlanAaaPolicyNasId3_Type.__name__ = "Integer32"
_CLWlanAaaPolicyNasId3_Object = MibTableColumn
cLWlanAaaPolicyNasId3 = _CLWlanAaaPolicyNasId3_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 3, 1, 5),
    _CLWlanAaaPolicyNasId3_Type()
)
cLWlanAaaPolicyNasId3.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanAaaPolicyNasId3.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanAaaPolicyNasId3.setDescription("This object specifies the NasId option 3. notconfigured - Not Configured sysname - System Name sysip - System IP Address sysmac - System MAC Address apip - AP's IP Address apname - AP's Name apmac - AP's MAC Address apethmac - AP's Ethernet MAC Address appolicytag - AP's Policy Tag apsitetag - AP's Site Tag ssid - SSID Name aplocation - AP's Location customstring - Custom String .")


class _CLWlanAaaPolicyRealm_Type(TruthValue):
    """Custom type cLWlanAaaPolicyRealm based on TruthValue"""
    defaultValue = 1


_CLWlanAaaPolicyRealm_Type.__name__ = "TruthValue"
_CLWlanAaaPolicyRealm_Object = MibTableColumn
cLWlanAaaPolicyRealm = _CLWlanAaaPolicyRealm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 3, 1, 6),
    _CLWlanAaaPolicyRealm_Type()
)
cLWlanAaaPolicyRealm.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanAaaPolicyRealm.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanAaaPolicyRealm.setDescription("This object specifies the user to enable or disable realm. TRUE means realm enable FALSE measn realm disable")


class _CLWlanAAAPolicyCustomString1_Type(SnmpAdminString):
    """Custom type cLWlanAAAPolicyCustomString1 based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 224),
    )


_CLWlanAAAPolicyCustomString1_Type.__name__ = "SnmpAdminString"
_CLWlanAAAPolicyCustomString1_Object = MibTableColumn
cLWlanAAAPolicyCustomString1 = _CLWlanAAAPolicyCustomString1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 3, 1, 7),
    _CLWlanAAAPolicyCustomString1_Type()
)
cLWlanAAAPolicyCustomString1.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanAAAPolicyCustomString1.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanAAAPolicyCustomString1.setDescription("This object specifies the custom string for nasid option1")


class _CLWlanAAAPolicyCustomString2_Type(SnmpAdminString):
    """Custom type cLWlanAAAPolicyCustomString2 based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 224),
    )


_CLWlanAAAPolicyCustomString2_Type.__name__ = "SnmpAdminString"
_CLWlanAAAPolicyCustomString2_Object = MibTableColumn
cLWlanAAAPolicyCustomString2 = _CLWlanAAAPolicyCustomString2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 3, 1, 8),
    _CLWlanAAAPolicyCustomString2_Type()
)
cLWlanAAAPolicyCustomString2.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanAAAPolicyCustomString2.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanAAAPolicyCustomString2.setDescription("This object specifies the custom string for nasid option2")


class _CLWlanAAAPolicyCustomString3_Type(SnmpAdminString):
    """Custom type cLWlanAAAPolicyCustomString3 based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 224),
    )


_CLWlanAAAPolicyCustomString3_Type.__name__ = "SnmpAdminString"
_CLWlanAAAPolicyCustomString3_Object = MibTableColumn
cLWlanAAAPolicyCustomString3 = _CLWlanAAAPolicyCustomString3_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 3, 1, 9),
    _CLWlanAAAPolicyCustomString3_Type()
)
cLWlanAAAPolicyCustomString3.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanAAAPolicyCustomString3.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanAAAPolicyCustomString3.setDescription("This object specifies the custom string for nasid option3")
_CLWlanPolicyMonitorIPv4InConfigTable_Object = MibTable
cLWlanPolicyMonitorIPv4InConfigTable = _CLWlanPolicyMonitorIPv4InConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 4)
)
if mibBuilder.loadTexts:
    cLWlanPolicyMonitorIPv4InConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyMonitorIPv4InConfigTable.setDescription("This table contains the list of IPv4 flow monitors configured for AVC in the input (or ingress) direction. Rows are added or deleted by explicit management actions initiated by the user from a network management station through the cLWlanMonitorIPv4InRowStatus object.")
_CLWlanPolicyMonitorIPv4InConfigEntry_Object = MibTableRow
cLWlanPolicyMonitorIPv4InConfigEntry = _CLWlanPolicyMonitorIPv4InConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 4, 1)
)
cLWlanPolicyMonitorIPv4InConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanWlanPolicyName"),
    (0, "CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanMonitorIPv4InName"),
)
if mibBuilder.loadTexts:
    cLWlanPolicyMonitorIPv4InConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyMonitorIPv4InConfigEntry.setDescription("Each entry in this table represents an IPv4 input flow monitor configured for AVC.")


class _CLWlanMonitorIPv4InName_Type(SnmpAdminString):
    """Custom type cLWlanMonitorIPv4InName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CLWlanMonitorIPv4InName_Type.__name__ = "SnmpAdminString"
_CLWlanMonitorIPv4InName_Object = MibTableColumn
cLWlanMonitorIPv4InName = _CLWlanMonitorIPv4InName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 4, 1, 1),
    _CLWlanMonitorIPv4InName_Type()
)
cLWlanMonitorIPv4InName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLWlanMonitorIPv4InName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanMonitorIPv4InName.setDescription("This object represents an IPv4 input flow monitor name configured for the policy profile.")
_CLWlanMonitorIPv4InRowStatus_Type = RowStatus
_CLWlanMonitorIPv4InRowStatus_Object = MibTableColumn
cLWlanMonitorIPv4InRowStatus = _CLWlanMonitorIPv4InRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 4, 1, 2),
    _CLWlanMonitorIPv4InRowStatus_Type()
)
cLWlanMonitorIPv4InRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanMonitorIPv4InRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanMonitorIPv4InRowStatus.setDescription("This object specifies the status column for this row and is used to create and delete specific instances of rows in this table. This table does not contain writable objects: once the row is created, the only further actions allowed are read or delete. The dynamically created rows should not change across SNMP agent restarts The following objects are mandatory for successful creation of an entry: cLWlanWlanPolicyName, cLWlanMonitorIPv4InName.")
_CLWlanPolicyMonitorIPv4OutConfigTable_Object = MibTable
cLWlanPolicyMonitorIPv4OutConfigTable = _CLWlanPolicyMonitorIPv4OutConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 5)
)
if mibBuilder.loadTexts:
    cLWlanPolicyMonitorIPv4OutConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyMonitorIPv4OutConfigTable.setDescription("This table contains the list of IPv4 flow monitors configured for AVC in the output (or egress) direction. Rows are added or deleted by explicit management actions initiated by the user from a network management station through the cLWlanMonitorIPv4OutRowStatus object.")
_CLWlanPolicyMonitorIPv4OutConfigEntry_Object = MibTableRow
cLWlanPolicyMonitorIPv4OutConfigEntry = _CLWlanPolicyMonitorIPv4OutConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 5, 1)
)
cLWlanPolicyMonitorIPv4OutConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanWlanPolicyName"),
    (0, "CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanMonitorIPv4OutName"),
)
if mibBuilder.loadTexts:
    cLWlanPolicyMonitorIPv4OutConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyMonitorIPv4OutConfigEntry.setDescription("Each entry in this table represents an IPv4 output flow monitor configured for AVC.")


class _CLWlanMonitorIPv4OutName_Type(SnmpAdminString):
    """Custom type cLWlanMonitorIPv4OutName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CLWlanMonitorIPv4OutName_Type.__name__ = "SnmpAdminString"
_CLWlanMonitorIPv4OutName_Object = MibTableColumn
cLWlanMonitorIPv4OutName = _CLWlanMonitorIPv4OutName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 5, 1, 1),
    _CLWlanMonitorIPv4OutName_Type()
)
cLWlanMonitorIPv4OutName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLWlanMonitorIPv4OutName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanMonitorIPv4OutName.setDescription("This object represents an IPv4 output flow monitor name configured for the policy profile.")
_CLWlanMonitorIPv4OutRowStatus_Type = RowStatus
_CLWlanMonitorIPv4OutRowStatus_Object = MibTableColumn
cLWlanMonitorIPv4OutRowStatus = _CLWlanMonitorIPv4OutRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 5, 1, 2),
    _CLWlanMonitorIPv4OutRowStatus_Type()
)
cLWlanMonitorIPv4OutRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanMonitorIPv4OutRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanMonitorIPv4OutRowStatus.setDescription("This object specifies the status column for this row and is used to create and delete specific instances of rows in this table. This table does not contain writable objects: once the row is created, the only further actions allowed are read or delete. The dynamically created rows should not change across SNMP agent restarts The following objects are mandatory for successful creation of an entry: cLWlanWlanPolicyName, cLWlanMonitorIPv4OutName.")
_CLWlanPolicyMonitorIPv6InConfigTable_Object = MibTable
cLWlanPolicyMonitorIPv6InConfigTable = _CLWlanPolicyMonitorIPv6InConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 6)
)
if mibBuilder.loadTexts:
    cLWlanPolicyMonitorIPv6InConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyMonitorIPv6InConfigTable.setDescription("This table contains the list of IPv6 flow monitors configured for AVC in the input (or ingress) direction. Rows are added or deleted by explicit management actions initiated by the user from a network management station through the cLWlanMonitorIPv6InRowStatus object.")
_CLWlanPolicyMonitorIPv6InConfigEntry_Object = MibTableRow
cLWlanPolicyMonitorIPv6InConfigEntry = _CLWlanPolicyMonitorIPv6InConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 6, 1)
)
cLWlanPolicyMonitorIPv6InConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanWlanPolicyName"),
    (0, "CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanMonitorIPv6InName"),
)
if mibBuilder.loadTexts:
    cLWlanPolicyMonitorIPv6InConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyMonitorIPv6InConfigEntry.setDescription("Each entry in this table represents an IPv6 input flow monitor configured for AVC.")


class _CLWlanMonitorIPv6InName_Type(SnmpAdminString):
    """Custom type cLWlanMonitorIPv6InName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CLWlanMonitorIPv6InName_Type.__name__ = "SnmpAdminString"
_CLWlanMonitorIPv6InName_Object = MibTableColumn
cLWlanMonitorIPv6InName = _CLWlanMonitorIPv6InName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 6, 1, 1),
    _CLWlanMonitorIPv6InName_Type()
)
cLWlanMonitorIPv6InName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLWlanMonitorIPv6InName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanMonitorIPv6InName.setDescription("This object represents an IPv6 input flow monitor name configured for the policy profile.")
_CLWlanMonitorIPv6InRowStatus_Type = RowStatus
_CLWlanMonitorIPv6InRowStatus_Object = MibTableColumn
cLWlanMonitorIPv6InRowStatus = _CLWlanMonitorIPv6InRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 6, 1, 2),
    _CLWlanMonitorIPv6InRowStatus_Type()
)
cLWlanMonitorIPv6InRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanMonitorIPv6InRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanMonitorIPv6InRowStatus.setDescription("This object specifies the status column for this row and is used to create and delete specific instances of rows in this table. This table does not contain writable objects: once the row is created, the only further actions allowed are read or delete. The dynamically created rows should not change across SNMP agent restarts The following objects are mandatory for successful creation of an entry: cLWlanWlanPolicyName, cLWlanMonitorIPv6InName.")
_CLWlanPolicyMonitorIPv6OutConfigTable_Object = MibTable
cLWlanPolicyMonitorIPv6OutConfigTable = _CLWlanPolicyMonitorIPv6OutConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 7)
)
if mibBuilder.loadTexts:
    cLWlanPolicyMonitorIPv6OutConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyMonitorIPv6OutConfigTable.setDescription("This table contains the list of IPv6 flow monitors configured for AVC in the output (or egress) direction. Rows are added or deleted by explicit management actions initiated by the user from a network management station through the cLWlanMonitorIPv6OutRowStatus object.")
_CLWlanPolicyMonitorIPv6OutConfigEntry_Object = MibTableRow
cLWlanPolicyMonitorIPv6OutConfigEntry = _CLWlanPolicyMonitorIPv6OutConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 7, 1)
)
cLWlanPolicyMonitorIPv6OutConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanWlanPolicyName"),
    (0, "CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanMonitorIPv6OutName"),
)
if mibBuilder.loadTexts:
    cLWlanPolicyMonitorIPv6OutConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyMonitorIPv6OutConfigEntry.setDescription("Each entry in this table represents an IPv6 output flow monitor configured for AVC.")


class _CLWlanMonitorIPv6OutName_Type(SnmpAdminString):
    """Custom type cLWlanMonitorIPv6OutName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CLWlanMonitorIPv6OutName_Type.__name__ = "SnmpAdminString"
_CLWlanMonitorIPv6OutName_Object = MibTableColumn
cLWlanMonitorIPv6OutName = _CLWlanMonitorIPv6OutName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 7, 1, 1),
    _CLWlanMonitorIPv6OutName_Type()
)
cLWlanMonitorIPv6OutName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLWlanMonitorIPv6OutName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanMonitorIPv6OutName.setDescription("This object represents an IPv6 output flow monitor name configured for the policy profile.")
_CLWlanMonitorIPv6OutRowStatus_Type = RowStatus
_CLWlanMonitorIPv6OutRowStatus_Object = MibTableColumn
cLWlanMonitorIPv6OutRowStatus = _CLWlanMonitorIPv6OutRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 7, 1, 2),
    _CLWlanMonitorIPv6OutRowStatus_Type()
)
cLWlanMonitorIPv6OutRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanMonitorIPv6OutRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanMonitorIPv6OutRowStatus.setDescription("This object specifies the status column for this row and is used to create and delete specific instances of rows in this table. This table does not contain writable objects: once the row is created, the only further actions allowed are read or delete. The dynamically created rows should not change across SNMP agent restarts The following objects are mandatory for successful creation of an entry: cLWlanWlanPolicyName, cLWlanMonitorIPv6OutName.")
_CLWlanPolicyCalendarProfileTable_Object = MibTable
cLWlanPolicyCalendarProfileTable = _CLWlanPolicyCalendarProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 8)
)
if mibBuilder.loadTexts:
    cLWlanPolicyCalendarProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyCalendarProfileTable.setDescription("This table represent calendar profile configuration under WLAN policy")
_CLWlanPolicyCalendarProfileEntry_Object = MibTableRow
cLWlanPolicyCalendarProfileEntry = _CLWlanPolicyCalendarProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 8, 1)
)
cLWlanPolicyCalendarProfileEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanWlanPolicyName"),
    (0, "CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyCalendarProfileName"),
)
if mibBuilder.loadTexts:
    cLWlanPolicyCalendarProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyCalendarProfileEntry.setDescription("Each entry in this table represents the information about action under calender profile for a given policy")


class _CLWlanPolicyCalendarProfileName_Type(SnmpAdminString):
    """Custom type cLWlanPolicyCalendarProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLWlanPolicyCalendarProfileName_Type.__name__ = "SnmpAdminString"
_CLWlanPolicyCalendarProfileName_Object = MibTableColumn
cLWlanPolicyCalendarProfileName = _CLWlanPolicyCalendarProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 8, 1, 1),
    _CLWlanPolicyCalendarProfileName_Type()
)
cLWlanPolicyCalendarProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLWlanPolicyCalendarProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyCalendarProfileName.setDescription("This object specifies unique instance of calendar profile")
_CLWlanPolicyCalendarProfileRowStatus_Type = RowStatus
_CLWlanPolicyCalendarProfileRowStatus_Object = MibTableColumn
cLWlanPolicyCalendarProfileRowStatus = _CLWlanPolicyCalendarProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 8, 1, 2),
    _CLWlanPolicyCalendarProfileRowStatus_Type()
)
cLWlanPolicyCalendarProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanPolicyCalendarProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyCalendarProfileRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")


class _CLWlanPolicyCalendarProfileWlan_Type(Integer32):
    """Custom type cLWlanPolicyCalendarProfileWlan based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("invalid", 0),
          ("enable", 1))
    )


_CLWlanPolicyCalendarProfileWlan_Type.__name__ = "Integer32"
_CLWlanPolicyCalendarProfileWlan_Object = MibTableColumn
cLWlanPolicyCalendarProfileWlan = _CLWlanPolicyCalendarProfileWlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 8, 1, 3),
    _CLWlanPolicyCalendarProfileWlan_Type()
)
cLWlanPolicyCalendarProfileWlan.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyCalendarProfileWlan.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyCalendarProfileWlan.setDescription("This object enables or disable wlan action on calender profile for a given policy profile invalid - No action is configured on calender profile enable - enables wlan action on calender profile.")


class _CLWlanPolicyCalendarProfileClientSession_Type(Integer32):
    """Custom type cLWlanPolicyCalendarProfileClientSession based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              2)
        )
    )
    namedValues = NamedValues(
        *(("invalid", 0),
          ("block", 2))
    )


_CLWlanPolicyCalendarProfileClientSession_Type.__name__ = "Integer32"
_CLWlanPolicyCalendarProfileClientSession_Object = MibTableColumn
cLWlanPolicyCalendarProfileClientSession = _CLWlanPolicyCalendarProfileClientSession_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 1, 2, 8, 1, 4),
    _CLWlanPolicyCalendarProfileClientSession_Type()
)
cLWlanPolicyCalendarProfileClientSession.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanPolicyCalendarProfileClientSession.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPolicyCalendarProfileClientSession.setDescription("This object enables or disable client session on calender profile. invalid - No action is configured on calender profile for a client sesion block - denies client association on calender profile.")
_CiscoLwappWlanPolicyConform_ObjectIdentity = ObjectIdentity
ciscoLwappWlanPolicyConform = _CiscoLwappWlanPolicyConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 3)
)
_CiscoLwappWlanPolicyCompliances_ObjectIdentity = ObjectIdentity
ciscoLwappWlanPolicyCompliances = _CiscoLwappWlanPolicyCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 3, 1)
)
_CiscoLwappWlanPolicyGroups_ObjectIdentity = ObjectIdentity
ciscoLwappWlanPolicyGroups = _CiscoLwappWlanPolicyGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 3, 2)
)

# Managed Objects groups

ciscoLwappWlanPolicyConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 3, 2, 1)
)
ciscoLwappWlanPolicyConfigGroup.setObjects(
      *(("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPlcyRowStatus"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDescription"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyInterfaceName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyCentralSwitchMode"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyCentralAuthMode"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDhcpCentral"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNatPatEnabled"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyAssocCentral"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyIPv4AclName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyIPv6AclName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyL2AclName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySessionTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyUserIdleTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyClientExclTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNativeProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySubscriberPolicyName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyHttpDeviceProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNetflowIPv4InputMonitorName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNetflowIPv4OutputMonitorName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNetflowIPv6InputMonitorName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNetflowIPv6OutputMonitorName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerSSIDInput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerSSIDOutput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerBSSIDInput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerBSSIDOutput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyBlacklistTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyBlacklistingCapability"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDhcpRequired"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDhcpServerIpAddress"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyAaaOverride"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNac"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyStatus"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyRadiusHttpProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyUserIdleThreshold"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosFastlane"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPDeviceProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Ascii"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Rid"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Enable"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Apmac"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Apethmac"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Apname"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Policytag"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Aplocation"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Vlanid"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Ssid"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySplitMacAcl"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyVlanCentralSwitching"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyPassiveClient"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNBARProtocolDiscovery"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyStaticIPMobility"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyConfigGroup.setDescription("This collection of objects represent the Policy configuration of WLAN to be passed to LWAPP AP")

ciscoLwappWlanPolicyConfigGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 3, 2, 2)
)
ciscoLwappWlanPolicyConfigGroupRev1.setObjects(
      *(("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPlcyRowStatus"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDescription"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyInterfaceName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyCentralSwitchMode"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyCentralAuthMode"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDhcpCentral"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNatPatEnabled"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyAssocCentral"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyIPv4AclName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyIPv6AclName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyL2AclName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySessionTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyUserIdleTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyClientExclTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNativeProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySubscriberPolicyName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyHttpDeviceProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNetflowIPv4InputMonitorName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNetflowIPv4OutputMonitorName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNetflowIPv6InputMonitorName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNetflowIPv6OutputMonitorName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerSSIDInput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerSSIDOutput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerBSSIDInput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerBSSIDOutput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyBlacklistTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyBlacklistingCapability"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDhcpRequired"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDhcpServerIpAddress"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyAaaOverride"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNac"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyStatus"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyRadiusHttpProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyUserIdleThreshold"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosFastlane"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPDeviceProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Ascii"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Rid"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Enable"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Apmac"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Apethmac"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Apname"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Policytag"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Aplocation"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Vlanid"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Ssid"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySplitMacAcl"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyVlanCentralSwitching"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyPassiveClient"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNBARProtocolDiscovery"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyStaticIPMobility"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "clWlanPolicyMobilityAnchor"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyBroadcastTagging"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyWgbVlan"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyReanchorClassmap"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanUmbrellaParamMapName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyAccountingList"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyAAAPolicyName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosCallSnooping"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDefaultSgt"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyInlineTagging"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySgaclEnforcement"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyConfigGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyConfigGroupRev1.setDescription("This collection of objects represent the Policy configuration of WLAN to be passed to LWAPP AP")

ciscoLwappWlanPolicyATFConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 3, 2, 3)
)
ciscoLwappWlanPolicyATFConfigGroup.setObjects(
      *(("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyATFRowStatus"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyATFPolicyName"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyATFConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyATFConfigGroup.setDescription("This collection of objects represent the ATF Policy name for 2.4ghz and 5ghz based on band id corresponding to WLAN policy.")

ciscoLwappWlanAaaPolicyConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 3, 2, 4)
)
ciscoLwappWlanAaaPolicyConfigGroup.setObjects(
      *(("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanAaaPolicyRowStatus"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanAaaPolicyNasId1"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanAaaPolicyNasId2"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanAaaPolicyNasId3"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanAaaPolicyRealm"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanAaaPolicyConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlanAaaPolicyConfigGroup.setDescription("This collection of objects represent the AAA Policy configuration of WLAN.")

ciscoLwappWlanPolicyConfigGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 3, 2, 5)
)
ciscoLwappWlanPolicyConfigGroupRev2.setObjects(
      *(("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPlcyRowStatus"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDescription"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyInterfaceName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyCentralSwitchMode"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyCentralAuthMode"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDhcpCentral"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNatPatEnabled"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyAssocCentral"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyIPv4AclName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyIPv6AclName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyL2AclName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySessionTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyUserIdleTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyClientExclTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNativeProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySubscriberPolicyName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyHttpDeviceProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerSSIDInput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerSSIDOutput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerBSSIDInput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerBSSIDOutput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyBlacklistTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyBlacklistingCapability"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDhcpRequired"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDhcpServerIpAddress"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyAaaOverride"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNac"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyStatus"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyRadiusHttpProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyUserIdleThreshold"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosFastlane"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPDeviceProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Ascii"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Rid"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Enable"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Apmac"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Apethmac"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Apname"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Policytag"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Aplocation"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Vlanid"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Ssid"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySplitMacAcl"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyVlanCentralSwitching"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyPassiveClient"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNBARProtocolDiscovery"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyStaticIPMobility"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "clWlanPolicyMobilityAnchor"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyBroadcastTagging"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyWgbVlan"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyReanchorClassmap"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanUmbrellaParamMapName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyAccountingList"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyAAAPolicyName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosCallSnooping"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDefaultSgt"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyInlineTagging"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySgaclEnforcement"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyConfigGroupRev2.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyConfigGroupRev2.setDescription("This collection of objects represents the Policy configuration of WLAN to be passed to LWAPP AP. This deprecates ciscoLwappWlanPolicyConfigGroupRev1")

ciscoLwappWlanPolicyConfigGroupFlowMonitor = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 3, 2, 6)
)
ciscoLwappWlanPolicyConfigGroupFlowMonitor.setObjects(
      *(("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanMonitorIPv4InRowStatus"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanMonitorIPv4OutRowStatus"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanMonitorIPv6InRowStatus"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanMonitorIPv6OutRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyConfigGroupFlowMonitor.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyConfigGroupFlowMonitor.setDescription("This collection of objects represents flow monitors configured for the wireless profile policy.")

ciscoLwappWlanPolicyConfigGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 3, 2, 7)
)
ciscoLwappWlanPolicyConfigGroupRev3.setObjects(
      *(("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPlcyRowStatus"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDescription"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyInterfaceName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyCentralSwitchMode"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyCentralAuthMode"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDhcpCentral"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNatPatEnabled"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyAssocCentral"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyIPv4AclName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyIPv6AclName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyL2AclName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySessionTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyUserIdleTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyClientExclTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNativeProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySubscriberPolicyName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyHttpDeviceProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerSSIDInput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerSSIDOutput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerBSSIDInput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerBSSIDOutput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyBlacklistTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyBlacklistingCapability"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDhcpRequired"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDhcpServerIpAddress"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyAaaOverride"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNac"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyStatus"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyRadiusHttpProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyUserIdleThreshold"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosFastlane"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPDeviceProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Ascii"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Rid"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Enable"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Apmac"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Apethmac"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Apname"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Policytag"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Aplocation"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Vlanid"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Ssid"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySplitMacAcl"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyVlanCentralSwitching"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyPassiveClient"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNBARProtocolDiscovery"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyStaticIPMobility"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "clWlanPolicyMobilityAnchor"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyBroadcastTagging"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyWgbVlan"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyReanchorClassmap"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanUmbrellaParamMapName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyAccountingList"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyAAAPolicyName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosCallSnooping"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDefaultSgt"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyInlineTagging"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySgaclEnforcement"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyMdnsPolicy"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyHotspotAnqpServer"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyConfigGroupRev3.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyConfigGroupRev3.setDescription("This collection of objects represents the Policy configuration of WLAN to be passed to LWAPP AP. This deprecates ciscoLwappWlanPolicyConfigGroupRev2")

ciscoLwappWlanPolicyConfigGroupCalenderProfile = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 3, 2, 8)
)
ciscoLwappWlanPolicyConfigGroupCalenderProfile.setObjects(
      *(("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyCalendarProfileRowStatus"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyCalendarProfileWlan"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyCalendarProfileClientSession"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyConfigGroupCalenderProfile.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyConfigGroupCalenderProfile.setDescription("This collection of objects represents calender profile configured for the wireless profile policy.")

ciscoLwappWlanPolicyConfigGroupRev4 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 3, 2, 9)
)
ciscoLwappWlanPolicyConfigGroupRev4.setObjects(
      *(("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPlcyRowStatus"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDescription"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyInterfaceName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyCentralSwitchMode"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyCentralAuthMode"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDhcpCentral"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNatPatEnabled"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyAssocCentral"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyIPv4AclName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyIPv6AclName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyL2AclName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySessionTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyUserIdleTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyClientExclTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNativeProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySubscriberPolicyName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyHttpDeviceProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerSSIDInput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerSSIDOutput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerBSSIDInput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerBSSIDOutput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyBlacklistTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyBlacklistingCapability"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDhcpRequired"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDhcpServerIpAddress"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyAaaOverride"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNac"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyStatus"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyRadiusHttpProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyUserIdleThreshold"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosFastlane"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPDeviceProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Ascii"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Rid"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Enable"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Apmac"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Apethmac"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Apname"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Policytag"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Aplocation"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Vlanid"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Ssid"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySplitMacAcl"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyVlanCentralSwitching"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyPassiveClient"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNBARProtocolDiscovery"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyStaticIPMobility"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "clWlanPolicyMobilityAnchor"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyBroadcastTagging"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyWgbVlan"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyReanchorClassmap"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanUmbrellaParamMapName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyAccountingList"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyAAAPolicyName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosCallSnooping"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDefaultSgt"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyInlineTagging"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySgaclEnforcement"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyMdnsPolicy"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyHotspotAnqpServer"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNacType"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyARPProxy"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyIPv6proxy"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyMulticastFilter"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQBSSLoad"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyConfigGroupRev4.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyConfigGroupRev4.setDescription("This collection of objects represents the Policy configuration of WLAN to be passed to LWAPP AP. This deprecates ciscoLwappWlanPolicyConfigGroupRev3")

ciscoLwappWlanPolicyConfigGroupRev5 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 3, 2, 10)
)
ciscoLwappWlanPolicyConfigGroupRev5.setObjects(
      *(("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPlcyRowStatus"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDescription"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyInterfaceName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyCentralSwitchMode"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyCentralAuthMode"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDhcpCentral"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNatPatEnabled"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyAssocCentral"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyIPv4AclName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyIPv6AclName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyL2AclName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySessionTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyUserIdleTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyClientExclTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNativeProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySubscriberPolicyName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyHttpDeviceProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerSSIDInput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerSSIDOutput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerBSSIDInput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosPerBSSIDOutput"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyBlacklistTimeout"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyBlacklistingCapability"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDhcpRequired"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDhcpServerIpAddress"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyAaaOverride"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNac"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyStatus"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyRadiusHttpProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyUserIdleThreshold"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosFastlane"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPDeviceProfiling"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Ascii"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Rid"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Enable"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Apmac"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Apethmac"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Apname"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Policytag"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Aplocation"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Vlanid"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDHCPOption82Ssid"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySplitMacAcl"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyVlanCentralSwitching"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyPassiveClient"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyNBARProtocolDiscovery"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyStaticIPMobility"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "clWlanPolicyMobilityAnchor"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyBroadcastTagging"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyWgbVlan"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyReanchorClassmap"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanUmbrellaParamMapName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyAccountingList"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyAAAPolicyName"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQosCallSnooping"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyDefaultSgt"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyInlineTagging"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicySgaclEnforcement"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyMdnsPolicy"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyHotspotAnqpServer"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyARPProxy"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyIPv6proxy"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyMulticastFilter"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "cLWlanPolicyQBSSLoad"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyConfigGroupRev5.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyConfigGroupRev5.setDescription("This collection of objects represents the Policy configuration of WLAN to be passed to LWAPP AP. This deprecates ciscoLwappWlanPolicyConfigGroupRev4")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoLwappWlanPolicyCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 3, 1, 1)
)
ciscoLwappWlanPolicyCompliance.setObjects(
    ("CISCO-LWAPP-WLAN-POLICY-MIB", "ciscoLwappWlanPolicyConfigGroup")
)
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoCapwapWlanPolicyMIB module.")

ciscoLwappWlanPolicyComplianceR01 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 3, 1, 2)
)
ciscoLwappWlanPolicyComplianceR01.setObjects(
      *(("CISCO-LWAPP-WLAN-POLICY-MIB", "ciscoLwappWlanPolicyConfigGroupRev1"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "ciscoLwappWlanPolicyATFConfigGroup"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "ciscoLwappWlanAaaPolicyConfigGroup"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyComplianceR01.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyComplianceR01.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappWlanPolicyMIB module. This deprecates ciscoLwappWlanPolicyCompliance.")

ciscoLwappWlanPolicyComplianceR02 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 3, 1, 3)
)
ciscoLwappWlanPolicyComplianceR02.setObjects(
      *(("CISCO-LWAPP-WLAN-POLICY-MIB", "ciscoLwappWlanPolicyConfigGroupRev2"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "ciscoLwappWlanPolicyATFConfigGroup"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "ciscoLwappWlanAaaPolicyConfigGroup"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyComplianceR02.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyComplianceR02.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappWlanPolicyMIB module. This deprecates ciscoLwappWlanPolicyComplianceR01.")

ciscoLwappWlanPolicyComplianceR03 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 3, 1, 4)
)
ciscoLwappWlanPolicyComplianceR03.setObjects(
      *(("CISCO-LWAPP-WLAN-POLICY-MIB", "ciscoLwappWlanPolicyConfigGroupRev2"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "ciscoLwappWlanPolicyATFConfigGroup"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "ciscoLwappWlanAaaPolicyConfigGroup"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "ciscoLwappWlanPolicyConfigGroupFlowMonitor"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyComplianceR03.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyComplianceR03.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappWlanPolicyMIB module. This adds ciscoLwappWlanPolicyConfigGroupFlowMonitor, and deprecates ciscoLwappWlanPolicyComplianceR02.")

ciscoLwappWlanPolicyComplianceR04 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 3, 1, 5)
)
ciscoLwappWlanPolicyComplianceR04.setObjects(
      *(("CISCO-LWAPP-WLAN-POLICY-MIB", "ciscoLwappWlanPolicyConfigGroupRev3"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "ciscoLwappWlanPolicyATFConfigGroup"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "ciscoLwappWlanAaaPolicyConfigGroup"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "ciscoLwappWlanPolicyConfigGroupFlowMonitor"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "ciscoLwappWlanPolicyConfigGroupCalenderProfile"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyComplianceR04.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyComplianceR04.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappWlanPolicyMIB module. This adds ciscoLwappWlanPolicyConfigGroupRev3, ciscoLwappWlanPolicyConfigGroupCalenderProfile and deprecates ciscoLwappWlanPolicyComplianceR03.")

ciscoLwappWlanPolicyComplianceR05 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 853, 3, 1, 6)
)
ciscoLwappWlanPolicyComplianceR05.setObjects(
      *(("CISCO-LWAPP-WLAN-POLICY-MIB", "ciscoLwappWlanPolicyConfigGroupRev4"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "ciscoLwappWlanPolicyATFConfigGroup"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "ciscoLwappWlanAaaPolicyConfigGroup"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "ciscoLwappWlanPolicyConfigGroupFlowMonitor"),
        ("CISCO-LWAPP-WLAN-POLICY-MIB", "ciscoLwappWlanPolicyConfigGroupCalenderProfile"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyComplianceR05.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappWlanPolicyComplianceR05.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappWlanPolicyMIB module. This adds ciscoLwappWlanPolicyConfigGroupRev4 and deprecates ciscoLwappWlanPolicyComplianceR04.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LWAPP-WLAN-POLICY-MIB",
    **{"ciscoCapwapWlanPolicyMIB": ciscoCapwapWlanPolicyMIB,
       "ciscoLwappWlanPolicyMIBNotifs": ciscoLwappWlanPolicyMIBNotifs,
       "ciscoLwappWlanPolicyMIBObjects": ciscoLwappWlanPolicyMIBObjects,
       "ciscoLwappWlanPolicyConfig": ciscoLwappWlanPolicyConfig,
       "cLWlanPolicyConfigTable": cLWlanPolicyConfigTable,
       "cLWlanPolicyConfigEntry": cLWlanPolicyConfigEntry,
       "cLWlanWlanPolicyName": cLWlanWlanPolicyName,
       "cLWlanPlcyRowStatus": cLWlanPlcyRowStatus,
       "cLWlanPolicyDescription": cLWlanPolicyDescription,
       "cLWlanPolicyInterfaceName": cLWlanPolicyInterfaceName,
       "cLWlanPolicyCentralSwitchMode": cLWlanPolicyCentralSwitchMode,
       "cLWlanPolicyCentralAuthMode": cLWlanPolicyCentralAuthMode,
       "cLWlanPolicyDhcpCentral": cLWlanPolicyDhcpCentral,
       "cLWlanPolicyNatPatEnabled": cLWlanPolicyNatPatEnabled,
       "cLWlanPolicyAssocCentral": cLWlanPolicyAssocCentral,
       "cLWlanPolicyIPv4AclName": cLWlanPolicyIPv4AclName,
       "cLWlanPolicyIPv6AclName": cLWlanPolicyIPv6AclName,
       "cLWlanPolicyL2AclName": cLWlanPolicyL2AclName,
       "cLWlanPolicySessionTimeout": cLWlanPolicySessionTimeout,
       "cLWlanPolicyUserIdleTimeout": cLWlanPolicyUserIdleTimeout,
       "cLWlanPolicyClientExclTimeout": cLWlanPolicyClientExclTimeout,
       "cLWlanPolicyNativeProfiling": cLWlanPolicyNativeProfiling,
       "cLWlanPolicySubscriberPolicyName": cLWlanPolicySubscriberPolicyName,
       "cLWlanPolicyHttpDeviceProfiling": cLWlanPolicyHttpDeviceProfiling,
       "cLWlanPolicyDHCPDeviceProfiling": cLWlanPolicyDHCPDeviceProfiling,
       "cLWlanPolicyNetflowIPv4InputMonitorName": cLWlanPolicyNetflowIPv4InputMonitorName,
       "cLWlanPolicyNetflowIPv4OutputMonitorName": cLWlanPolicyNetflowIPv4OutputMonitorName,
       "cLWlanPolicyNetflowIPv6InputMonitorName": cLWlanPolicyNetflowIPv6InputMonitorName,
       "cLWlanPolicyNetflowIPv6OutputMonitorName": cLWlanPolicyNetflowIPv6OutputMonitorName,
       "cLWlanPolicyQosPerSSIDInput": cLWlanPolicyQosPerSSIDInput,
       "cLWlanPolicyQosPerSSIDOutput": cLWlanPolicyQosPerSSIDOutput,
       "cLWlanPolicyQosPerBSSIDInput": cLWlanPolicyQosPerBSSIDInput,
       "cLWlanPolicyQosPerBSSIDOutput": cLWlanPolicyQosPerBSSIDOutput,
       "cLWlanPolicyBlacklistTimeout": cLWlanPolicyBlacklistTimeout,
       "cLWlanPolicyBlacklistingCapability": cLWlanPolicyBlacklistingCapability,
       "cLWlanPolicyDhcpRequired": cLWlanPolicyDhcpRequired,
       "cLWlanPolicyDhcpServerIpAddress": cLWlanPolicyDhcpServerIpAddress,
       "cLWlanPolicyAaaOverride": cLWlanPolicyAaaOverride,
       "cLWlanPolicyNac": cLWlanPolicyNac,
       "cLWlanPolicyStatus": cLWlanPolicyStatus,
       "cLWlanPolicyRadiusHttpProfiling": cLWlanPolicyRadiusHttpProfiling,
       "cLWlanPolicyUserIdleThreshold": cLWlanPolicyUserIdleThreshold,
       "cLWlanPolicyQosFastlane": cLWlanPolicyQosFastlane,
       "cLWlanPolicyDHCPOption82Ascii": cLWlanPolicyDHCPOption82Ascii,
       "cLWlanPolicyDHCPOption82Rid": cLWlanPolicyDHCPOption82Rid,
       "cLWlanPolicyDHCPOption82Enable": cLWlanPolicyDHCPOption82Enable,
       "cLWlanPolicyDHCPOption82Apmac": cLWlanPolicyDHCPOption82Apmac,
       "cLWlanPolicyDHCPOption82Apethmac": cLWlanPolicyDHCPOption82Apethmac,
       "cLWlanPolicyDHCPOption82Apname": cLWlanPolicyDHCPOption82Apname,
       "cLWlanPolicyDHCPOption82Policytag": cLWlanPolicyDHCPOption82Policytag,
       "cLWlanPolicyDHCPOption82Aplocation": cLWlanPolicyDHCPOption82Aplocation,
       "cLWlanPolicyDHCPOption82Vlanid": cLWlanPolicyDHCPOption82Vlanid,
       "cLWlanPolicyDHCPOption82Ssid": cLWlanPolicyDHCPOption82Ssid,
       "cLWlanPolicySplitMacAcl": cLWlanPolicySplitMacAcl,
       "cLWlanPolicyVlanCentralSwitching": cLWlanPolicyVlanCentralSwitching,
       "cLWlanPolicyPassiveClient": cLWlanPolicyPassiveClient,
       "cLWlanPolicyNBARProtocolDiscovery": cLWlanPolicyNBARProtocolDiscovery,
       "cLWlanPolicyStaticIPMobility": cLWlanPolicyStaticIPMobility,
       "clWlanPolicyMobilityAnchor": clWlanPolicyMobilityAnchor,
       "cLWlanPolicyBroadcastTagging": cLWlanPolicyBroadcastTagging,
       "cLWlanPolicyWgbVlan": cLWlanPolicyWgbVlan,
       "cLWlanPolicyReanchorClassmap": cLWlanPolicyReanchorClassmap,
       "cLWlanUmbrellaParamMapName": cLWlanUmbrellaParamMapName,
       "cLWlanPolicyAccountingList": cLWlanPolicyAccountingList,
       "cLWlanPolicyAAAPolicyName": cLWlanPolicyAAAPolicyName,
       "cLWlanPolicyQosCallSnooping": cLWlanPolicyQosCallSnooping,
       "cLWlanPolicyDefaultSgt": cLWlanPolicyDefaultSgt,
       "cLWlanPolicyInlineTagging": cLWlanPolicyInlineTagging,
       "cLWlanPolicySgaclEnforcement": cLWlanPolicySgaclEnforcement,
       "cLWlanPolicyMdnsPolicy": cLWlanPolicyMdnsPolicy,
       "cLWlanPolicyHotspotAnqpServer": cLWlanPolicyHotspotAnqpServer,
       "cLWlanPolicyNacType": cLWlanPolicyNacType,
       "cLWlanPolicyARPProxy": cLWlanPolicyARPProxy,
       "cLWlanPolicyIPv6proxy": cLWlanPolicyIPv6proxy,
       "cLWlanPolicyMulticastFilter": cLWlanPolicyMulticastFilter,
       "cLWlanPolicyQBSSLoad": cLWlanPolicyQBSSLoad,
       "cLWlanPolicyL3Access": cLWlanPolicyL3Access,
       "cLWlanPolicyATFPolicyNameConfigTable": cLWlanPolicyATFPolicyNameConfigTable,
       "cLWlanPolicyATFPolicyNameConfigEntry": cLWlanPolicyATFPolicyNameConfigEntry,
       "cLWlanPolicyBandId": cLWlanPolicyBandId,
       "cLWlanPolicyATFRowStatus": cLWlanPolicyATFRowStatus,
       "cLWlanPolicyATFPolicyName": cLWlanPolicyATFPolicyName,
       "cLWlanAaaPolicyConfigTable": cLWlanAaaPolicyConfigTable,
       "cLWlanAaaPolicyConfigEntry": cLWlanAaaPolicyConfigEntry,
       "cLWlanAaaPolicyName": cLWlanAaaPolicyName,
       "cLWlanAaaPolicyRowStatus": cLWlanAaaPolicyRowStatus,
       "cLWlanAaaPolicyNasId1": cLWlanAaaPolicyNasId1,
       "cLWlanAaaPolicyNasId2": cLWlanAaaPolicyNasId2,
       "cLWlanAaaPolicyNasId3": cLWlanAaaPolicyNasId3,
       "cLWlanAaaPolicyRealm": cLWlanAaaPolicyRealm,
       "cLWlanAAAPolicyCustomString1": cLWlanAAAPolicyCustomString1,
       "cLWlanAAAPolicyCustomString2": cLWlanAAAPolicyCustomString2,
       "cLWlanAAAPolicyCustomString3": cLWlanAAAPolicyCustomString3,
       "cLWlanPolicyMonitorIPv4InConfigTable": cLWlanPolicyMonitorIPv4InConfigTable,
       "cLWlanPolicyMonitorIPv4InConfigEntry": cLWlanPolicyMonitorIPv4InConfigEntry,
       "cLWlanMonitorIPv4InName": cLWlanMonitorIPv4InName,
       "cLWlanMonitorIPv4InRowStatus": cLWlanMonitorIPv4InRowStatus,
       "cLWlanPolicyMonitorIPv4OutConfigTable": cLWlanPolicyMonitorIPv4OutConfigTable,
       "cLWlanPolicyMonitorIPv4OutConfigEntry": cLWlanPolicyMonitorIPv4OutConfigEntry,
       "cLWlanMonitorIPv4OutName": cLWlanMonitorIPv4OutName,
       "cLWlanMonitorIPv4OutRowStatus": cLWlanMonitorIPv4OutRowStatus,
       "cLWlanPolicyMonitorIPv6InConfigTable": cLWlanPolicyMonitorIPv6InConfigTable,
       "cLWlanPolicyMonitorIPv6InConfigEntry": cLWlanPolicyMonitorIPv6InConfigEntry,
       "cLWlanMonitorIPv6InName": cLWlanMonitorIPv6InName,
       "cLWlanMonitorIPv6InRowStatus": cLWlanMonitorIPv6InRowStatus,
       "cLWlanPolicyMonitorIPv6OutConfigTable": cLWlanPolicyMonitorIPv6OutConfigTable,
       "cLWlanPolicyMonitorIPv6OutConfigEntry": cLWlanPolicyMonitorIPv6OutConfigEntry,
       "cLWlanMonitorIPv6OutName": cLWlanMonitorIPv6OutName,
       "cLWlanMonitorIPv6OutRowStatus": cLWlanMonitorIPv6OutRowStatus,
       "cLWlanPolicyCalendarProfileTable": cLWlanPolicyCalendarProfileTable,
       "cLWlanPolicyCalendarProfileEntry": cLWlanPolicyCalendarProfileEntry,
       "cLWlanPolicyCalendarProfileName": cLWlanPolicyCalendarProfileName,
       "cLWlanPolicyCalendarProfileRowStatus": cLWlanPolicyCalendarProfileRowStatus,
       "cLWlanPolicyCalendarProfileWlan": cLWlanPolicyCalendarProfileWlan,
       "cLWlanPolicyCalendarProfileClientSession": cLWlanPolicyCalendarProfileClientSession,
       "ciscoLwappWlanPolicyConform": ciscoLwappWlanPolicyConform,
       "ciscoLwappWlanPolicyCompliances": ciscoLwappWlanPolicyCompliances,
       "ciscoLwappWlanPolicyCompliance": ciscoLwappWlanPolicyCompliance,
       "ciscoLwappWlanPolicyComplianceR01": ciscoLwappWlanPolicyComplianceR01,
       "ciscoLwappWlanPolicyComplianceR02": ciscoLwappWlanPolicyComplianceR02,
       "ciscoLwappWlanPolicyComplianceR03": ciscoLwappWlanPolicyComplianceR03,
       "ciscoLwappWlanPolicyComplianceR04": ciscoLwappWlanPolicyComplianceR04,
       "ciscoLwappWlanPolicyComplianceR05": ciscoLwappWlanPolicyComplianceR05,
       "ciscoLwappWlanPolicyGroups": ciscoLwappWlanPolicyGroups,
       "ciscoLwappWlanPolicyConfigGroup": ciscoLwappWlanPolicyConfigGroup,
       "ciscoLwappWlanPolicyConfigGroupRev1": ciscoLwappWlanPolicyConfigGroupRev1,
       "ciscoLwappWlanPolicyATFConfigGroup": ciscoLwappWlanPolicyATFConfigGroup,
       "ciscoLwappWlanAaaPolicyConfigGroup": ciscoLwappWlanAaaPolicyConfigGroup,
       "ciscoLwappWlanPolicyConfigGroupRev2": ciscoLwappWlanPolicyConfigGroupRev2,
       "ciscoLwappWlanPolicyConfigGroupFlowMonitor": ciscoLwappWlanPolicyConfigGroupFlowMonitor,
       "ciscoLwappWlanPolicyConfigGroupRev3": ciscoLwappWlanPolicyConfigGroupRev3,
       "ciscoLwappWlanPolicyConfigGroupCalenderProfile": ciscoLwappWlanPolicyConfigGroupCalenderProfile,
       "ciscoLwappWlanPolicyConfigGroupRev4": ciscoLwappWlanPolicyConfigGroupRev4,
       "ciscoLwappWlanPolicyConfigGroupRev5": ciscoLwappWlanPolicyConfigGroupRev5}
)
