# SNMP MIB module (CISCO-LWAPP-WLAN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LWAPP-WLAN-MIB.my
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CiscoURLStringOrEmpty,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoURLStringOrEmpty")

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
 MacAddress,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoLwappWlanMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 512)
)
if mibBuilder.loadTexts:
    ciscoLwappWlanMIB.setRevisions(
        ("2020-04-28 00:00",
         "2020-04-01 00:00",
         "2020-03-31 00:00",
         "2019-04-09 00:00",
         "2018-09-03 00:00",
         "2018-07-05 00:00",
         "2018-03-07 00:00",
         "2017-07-22 00:00",
         "2016-12-08 00:00",
         "2016-12-08 00:00",
         "2016-04-07 00:00",
         "2015-04-23 00:00",
         "2015-04-17 00:00",
         "2014-11-05 00:00",
         "2013-03-30 00:00",
         "2012-06-21 00:00",
         "2011-03-10 00:00",
         "2010-03-03 00:00",
         "2007-04-02 00:00",
         "2007-02-03 00:00",
         "2006-03-21 00:00")
    )
if mibBuilder.loadTexts:
    ciscoLwappWlanMIB.setLastUpdated("202004280000Z")
if mibBuilder.loadTexts:
    ciscoLwappWlanMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoLwappWlanMIB.setContactInfo("Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS Email: cs-wnbu-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoLwappWlanMIB.setDescription("This MIB is intended to be implemented on all those devices operating as Central Controllers (CC) that terminate the Light Weight Access Point Protocol tunnel from Cisco Light-weight LWAPP Access Points. This MIB helps to manage the WLANs on the controller. The relationship between CC and the LWAPP APs can be depicted as follows: +......+ +......+ +......+ +......+ + + + + + + + + + CC + + CC + + CC + + CC + + + + + + + + + +......+ +......+ +......+ +......+ .. . . . .. . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ +......+ + + + + + + + + + + + AP + + AP + + AP + + AP + + AP + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ . . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ +......+ + + + + + + + + + + + MN + + MN + + MN + + MN + + MN + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ The LWAPP tunnel exists between the controller and the APs. The MNs communicate with the APs through the protocol defined by the 802.11 standard. LWAPP APs, upon bootup, discover and join one of the controllers and the controller pushes the configuration, that includes the WLAN parameters, to the LWAPP APs. The APs then encapsulate all the 802.11 frames from wireless clients inside LWAPP frames and forward the LWAPP frames to the controller. GLOSSARY Access Point ( AP ) An entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. LWAPP APs encapsulate all the 802.11 frames in LWAPP frames and sends it to the controller to which it is logically connected to. Central Controller ( CC ) The central entity that terminates the LWAPP protocol tunnel from the LWAPP APs. Throughout this MIB, this entity also referred to as 'controller'. Light Weight Access Point Protocol ( LWAPP ) This is a generic protocol that defines the communication between the Access Points and the controllers. Mobile Node ( MN ) A roaming 802.11 wireless device in a wireless network associated with an access point. Access Control List ( ACL ) A list of rules used to restrict the traffic reaching an interface or the CPU or WLAN. Each ACL is an ordered set of rules and actions. If a rule matches then the action for that rule is applied to the packet. 802.1x The IEEE ratified standard for enforcing port based access control. This was originally intended for use on wired LANs and later extended for use in 802.11 WLAN environments. This defines an architecture with three main parts - a supplicant (Ex. an 802.11 wireless client), an authenticator (the AP) and an authentication server(a Radius server). The authenticator passes messages back and forth between the supplicant and the authentication server to enable the supplicant get authenticated to the network. Temporal Key Integrity Protocol ( TKIP ) A security protocol defined to enhance the limitations of WEP. Message Integrity Check and per-packet keying on all WEP-encrypted frames are two significant enhancements provided by TKIP to WEP. Cisco Key Integrity Protocol ( CKIP ) A proprietary implementation similar to TKIP. CKIP implements key permutation for protecting the CKIP key against attacks. Other features of CKIP include expansion of encryption key to 16 bytes of length for key protection and MIC to ensure data integrity. Wired Equivalent Privacy ( WEP ) A security method defined by 802.11. WEP uses a symmetric key stream cipher called RC4 to encrypt the data packets. Wi-Fi Protected Access ( WPA ) Wi-Fi Protected Access (WPA and WPA2) are security systems created in response to several serious weaknesses found in Wired Equivalent Privacy (WEP). WPA implements the majority of the IEEE 802.11i standard, and was intended as an intermediate measure to take the place of WEP while 802.11i was prepared. WPA is designed to work with all wireless network interface cards, but not necessarily with first generation wireless access points. WLAN Layer 2 Security WLAN layer 2 (MAC) security defines the encryption and authentication approaches such as 802.1x, WPA, WPA2, CKIP and WEP. Delivery Traffic Indication Map ( DTIM ) DTIM is measured in beacon intervals and is the time period during which multicast/broadcast packets are sent to clients. This helps client to go in Power Saving mode and helps to save battery power. Network Admission Control (NAC) Cisco NAC uses the network infrastructure to enforce security policy compliance on all devices that seek to access network computing resources. With the Cisco NAC appliance, network administrators can authenticate, authorize, evaluate, and remediate wired, wireless, and remote users and their machines prior to network access. The Cisco NAC appliance identifies whether networked devices such as laptops, IP phones, or game consoles are compliant with network security policies, and repairs any vulnerabilities before it permits access to the network. Out of Band (OOB) Out-of-band deployments require user traffic to traverse through the NAC appliance only within authentication, posture assessment, and remediation. When a user is authenticated and passes all policy checks, the traffic is switched normally through the network and bypasses the NAC server. Band Select The 2.4 GHz band is congested and clients have to contend with numerous performance challenges. These consist of interference from Bluetooth, microwave ovens, cordless phones, etc.; protection mechanisms from 802.11b legacy clients; and co-channel interference from other access points due to 802.11bg?s limit of three non-overlapping channels. Allowing client Wi-Fi radios capable of dual band (2.4 and 5 GHz) operation move to the less congested 5 GHz radios would improve the overall performance of the network. The Band Select algorithm is based on probe response suppression on clients 2.4G radio. The feature is OFF by default and has to be manually switched ON globally for a WLC. It can be optionally over-ridden per-SSID to disallow it. Network Access Identifier ( NAI ) In order to provide roaming services, it is necessary to have a standardized method for identifying users. NAI is actually the user identity submitted by the client during network authentication. KTS (Key Telephone System) Key Telephone System is an alternative to a private branch exchange (PBX)phone system. A KTS is equipped with several buttons that allow a caller to directly select outgoing lines or incoming calls, and use intercom and conference facilities. HALO (Hyperlocation) Hyperlocation is a technique of calculating location using Angle of Arrival(AoA) tracks 802.11 OFDM clients (meaning 802.11a/g/n/ac clients) that are associated(connected) on the network and is able to do so with much higher accuracy than conventional Real Time Location Systems(RTLS) that rely on only RSSI (RF Signal Strength). PakRSSI (Packet Received Signal Strength Indicator) PakRSSI is a measurement of the power present in a received radio signal. POE (Power Over Ethernet) Power over Ethernet or PoE describes any of several standardized or ad-hoc systems which pass electrical power along with data on Ethernet cabling. This allows a single cable to provide both data connection and electrical power to devices such as wireless access points or IP cameras. Multicast Domain Name System (mDNS) This is the underlying protocol that is used for Service advertisement and discovery in technologies like Bonjour, Zero Touch Configuration REFERENCE [1] Wireless LAN Medium Access Control ( MAC ) and Physical Layer ( PHY ) Specifications. [2] Draft-obara-capwap-lwapp-00.txt, IETF Light Weight Access Point Protocol [3] IEEE 802.11 - The original 1 Mbit/s and 2 Mbit/s, 2.4 GHz RF and IR standard.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoLwappWlanMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoLwappWlanMIBNotifs = _CiscoLwappWlanMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 0)
)
_CiscoLwappWlanMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLwappWlanMIBObjects = _CiscoLwappWlanMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1)
)
_CiscoLwappWlanConfig_ObjectIdentity = ObjectIdentity
ciscoLwappWlanConfig = _CiscoLwappWlanConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1)
)
_CLWlanConfigTable_Object = MibTable
cLWlanConfigTable = _CLWlanConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cLWlanConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanConfigTable.setDescription("This table represents the WLAN configuration sent by the controller to the LWAPP APs for their operation. LWAPP APs exchange configuration messages with the controller and get the required configuration for their 802.11 related operations. As part of these messages, the WLAN configuration is pushed by the controller to the LWAPP APs. This table doesn't have any dependencies on other existing tables. By defining cLWlanIndex, the unique identifier for a WLAN, this table provides a common index structure for use in several other new tables that populate information on security related attributes like authentication, encryption, 802.11 parameters, Quality-of-Service attributes etc., that would relate to a particular WLAN. Rows are added or deleted by explicit management actions initiated by the user from a network management station through the cLWlanRowStatus object.")
_CLWlanConfigEntry_Object = MibTableRow
cLWlanConfigEntry = _CLWlanConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1)
)
cLWlanConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanIndex"),
)
if mibBuilder.loadTexts:
    cLWlanConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanConfigEntry.setDescription("Each entry in this table represents the WLAN configuration sent by the controller to LWAPP APs for use during their operations. entries can be added/deleted by explicit management actions by NMS or by user console")


class _CLWlanIndex_Type(Unsigned32):
    """Custom type cLWlanIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 517),
    )


_CLWlanIndex_Type.__name__ = "Unsigned32"
_CLWlanIndex_Object = MibTableColumn
cLWlanIndex = _CLWlanIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 1),
    _CLWlanIndex_Type()
)
cLWlanIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLWlanIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanIndex.setDescription("This object uniquely identifies one instance of a WLAN on the controller. The value 513-517 indicates wired clients.")
_CLWlanRowStatus_Type = RowStatus
_CLWlanRowStatus_Object = MibTableColumn
cLWlanRowStatus = _CLWlanRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 2),
    _CLWlanRowStatus_Type()
)
cLWlanRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanRowStatus.setDescription("This is the status column for this row and used to create, modify and delete specific instances of rows in this table. This table supports modification of writable objects when the RowStatus is 'active'. The following objects are mandatory for successful creation of an entry: cLWlanProfileName cLWlanSsid.")


class _CLWlanProfileName_Type(SnmpAdminString):
    """Custom type cLWlanProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CLWlanProfileName_Type.__name__ = "SnmpAdminString"
_CLWlanProfileName_Object = MibTableColumn
cLWlanProfileName = _CLWlanProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 3),
    _CLWlanProfileName_Type()
)
cLWlanProfileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanProfileName.setDescription("This object represents the profile name assigned to this WLAN. The name assigned to a WLAN has to be unique across all the WLANs on the controller. An administrator can assign a meaningful name that could later be used to refer a particular WLAN on the controller. This object cannot be modified when cLWlanRowStatus is 'active'.")


class _CLWlanSsid_Type(OctetString):
    """Custom type cLWlanSsid based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLWlanSsid_Type.__name__ = "OctetString"
_CLWlanSsid_Object = MibTableColumn
cLWlanSsid = _CLWlanSsid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 4),
    _CLWlanSsid_Type()
)
cLWlanSsid.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanSsid.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanSsid.setDescription("This object represents the SSID assigned to this WLAN. The access points will broadcast this SSID on this WLAN. Different WLAN could use the same SSID as long as the layer 2 security is different. This object cannot be modified when cLWlanRowStatus is 'active'.")


class _CLWlanDiagChan_Type(TruthValue):
    """Custom type cLWlanDiagChan based on TruthValue"""
    defaultValue = 2


_CLWlanDiagChan_Type.__name__ = "TruthValue"
_CLWlanDiagChan_Object = MibTableColumn
cLWlanDiagChan = _CLWlanDiagChan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 5),
    _CLWlanDiagChan_Type()
)
cLWlanDiagChan.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanDiagChan.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanDiagChan.setDescription("This object is used to configure this WLAN as a diagnostic WLAN. A value of 'true' indicates that the WLAN can be used for diagnostic purposes. A value of 'false' indicates that the WLAN can not be used for diagnostic purposes.")


class _CLWlanStorageType_Type(StorageType):
    """Custom type cLWlanStorageType based on StorageType"""
    defaultValue = 3


_CLWlanStorageType_Type.__name__ = "StorageType"
_CLWlanStorageType_Object = MibTableColumn
cLWlanStorageType = _CLWlanStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 6),
    _CLWlanStorageType_Type()
)
cLWlanStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanStorageType.setDescription("This object represnts the storage type for this conceptual row.")
_CLWlanIsWired_Type = TruthValue
_CLWlanIsWired_Object = MibTableColumn
cLWlanIsWired = _CLWlanIsWired_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 7),
    _CLWlanIsWired_Type()
)
cLWlanIsWired.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanIsWired.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanIsWired.setDescription("This object is used to configure this WLAN as a wired or wireless WLAN. A value of 'true' indicates that this is a wired WLAN. A value of 'false' indicates that this is a wireless WLAN.")


class _CLWlanIngressInterface_Type(OctetString):
    """Custom type cLWlanIngressInterface based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CLWlanIngressInterface_Type.__name__ = "OctetString"
_CLWlanIngressInterface_Object = MibTableColumn
cLWlanIngressInterface = _CLWlanIngressInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 8),
    _CLWlanIngressInterface_Type()
)
cLWlanIngressInterface.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanIngressInterface.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanIngressInterface.setDescription("This object represents the ingress interface attached to the wireless lan.")


class _CLWlanNACSupport_Type(TruthValue):
    """Custom type cLWlanNACSupport based on TruthValue"""
    defaultValue = 2


_CLWlanNACSupport_Type.__name__ = "TruthValue"
_CLWlanNACSupport_Object = MibTableColumn
cLWlanNACSupport = _CLWlanNACSupport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 9),
    _CLWlanNACSupport_Type()
)
cLWlanNACSupport.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanNACSupport.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanNACSupport.setDescription("This object is used to configure the NAC- Out Of Band(OOB) support for the WLAN. A value of 'true' indicates that the WLAN supports the NAC- Out Of Band(OOB) feature. A value of 'false' indicates that the WLAN does not support the NAC- Out Of Band(OOB) feature.")
_CLWlanWepKeyChange_Type = TimeStamp
_CLWlanWepKeyChange_Object = MibTableColumn
cLWlanWepKeyChange = _CLWlanWepKeyChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 10),
    _CLWlanWepKeyChange_Type()
)
cLWlanWepKeyChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLWlanWepKeyChange.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanWepKeyChange.setDescription("This object represents the time when the static WEP key was changed by the user.")


class _CLWlanChdEnable_Type(TruthValue):
    """Custom type cLWlanChdEnable based on TruthValue"""
    defaultValue = 1


_CLWlanChdEnable_Type.__name__ = "TruthValue"
_CLWlanChdEnable_Object = MibTableColumn
cLWlanChdEnable = _CLWlanChdEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 11),
    _CLWlanChdEnable_Type()
)
cLWlanChdEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanChdEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanChdEnable.setDescription("This object indicates whether Coverage Hole Detection (CHD) is enabled on the controller. A value of 'true' indicates CHD is on and a value of 'false' indicates CHD is turned off for this WLAN.")


class _CLWlan802dot11anDTIM_Type(Unsigned32):
    """Custom type cLWlan802dot11anDTIM based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CLWlan802dot11anDTIM_Type.__name__ = "Unsigned32"
_CLWlan802dot11anDTIM_Object = MibTableColumn
cLWlan802dot11anDTIM = _CLWlan802dot11anDTIM_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 12),
    _CLWlan802dot11anDTIM_Type()
)
cLWlan802dot11anDTIM.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan802dot11anDTIM.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan802dot11anDTIM.setUnits("Beacon Intervals")
if mibBuilder.loadTexts:
    cLWlan802dot11anDTIM.setDescription("This object represents DTIM configuration per WLAN for each 802.11 network. The DTIM value is measured in Beacon Intervals.")


class _CLWlan802dot11bgnDTIM_Type(Unsigned32):
    """Custom type cLWlan802dot11bgnDTIM based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CLWlan802dot11bgnDTIM_Type.__name__ = "Unsigned32"
_CLWlan802dot11bgnDTIM_Object = MibTableColumn
cLWlan802dot11bgnDTIM = _CLWlan802dot11bgnDTIM_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 13),
    _CLWlan802dot11bgnDTIM_Type()
)
cLWlan802dot11bgnDTIM.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan802dot11bgnDTIM.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan802dot11bgnDTIM.setUnits("Beacon Intervals")
if mibBuilder.loadTexts:
    cLWlan802dot11bgnDTIM.setDescription("This object represents DTIM configuration per WLAN for each 802.11 network. The DTIM value is measured in Beacon Intervals.")


class _CLWlanLoadBalancingEnable_Type(TruthValue):
    """Custom type cLWlanLoadBalancingEnable based on TruthValue"""
    defaultValue = 1


_CLWlanLoadBalancingEnable_Type.__name__ = "TruthValue"
_CLWlanLoadBalancingEnable_Object = MibTableColumn
cLWlanLoadBalancingEnable = _CLWlanLoadBalancingEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 14),
    _CLWlanLoadBalancingEnable_Type()
)
cLWlanLoadBalancingEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanLoadBalancingEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanLoadBalancingEnable.setDescription("This object indicates whether Load Balancing is enabled on the controller for this WLAN . A value of 'true' indicates Load Balance is on and a value of 'false' indicates Load Balance is turned off for this WLAN.")


class _CLWlanBandSelectEnable_Type(TruthValue):
    """Custom type cLWlanBandSelectEnable based on TruthValue"""
    defaultValue = 1


_CLWlanBandSelectEnable_Type.__name__ = "TruthValue"
_CLWlanBandSelectEnable_Object = MibTableColumn
cLWlanBandSelectEnable = _CLWlanBandSelectEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 15),
    _CLWlanBandSelectEnable_Type()
)
cLWlanBandSelectEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanBandSelectEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanBandSelectEnable.setDescription("This object indicates whether Band Select is enabled on the controller for this WLAN. A value of 'true' indicates Band Select is on and a value of 'false' indicates Band Select is turned off for this WLAN.")


class _CLWlanPassiveClientEnable_Type(TruthValue):
    """Custom type cLWlanPassiveClientEnable based on TruthValue"""
    defaultValue = 2


_CLWlanPassiveClientEnable_Type.__name__ = "TruthValue"
_CLWlanPassiveClientEnable_Object = MibTableColumn
cLWlanPassiveClientEnable = _CLWlanPassiveClientEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 16),
    _CLWlanPassiveClientEnable_Type()
)
cLWlanPassiveClientEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanPassiveClientEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanPassiveClientEnable.setDescription("This object specifies whether passive client is enabled on the controller for this WLAN. A value of 'true' indicates passive client is on and a value of 'false' indicates passive client is turned off for this WLAN.")


class _CLWlanReAnchorRoamedVoiceClientsEnable_Type(TruthValue):
    """Custom type cLWlanReAnchorRoamedVoiceClientsEnable based on TruthValue"""
    defaultValue = 2


_CLWlanReAnchorRoamedVoiceClientsEnable_Type.__name__ = "TruthValue"
_CLWlanReAnchorRoamedVoiceClientsEnable_Object = MibTableColumn
cLWlanReAnchorRoamedVoiceClientsEnable = _CLWlanReAnchorRoamedVoiceClientsEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 17),
    _CLWlanReAnchorRoamedVoiceClientsEnable_Type()
)
cLWlanReAnchorRoamedVoiceClientsEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanReAnchorRoamedVoiceClientsEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanReAnchorRoamedVoiceClientsEnable.setDescription("This object specifies whether the Roamed Voice Client Re-Anchoring feature is enabled on the controller for this WLAN. A value of 'true' indicates the roamed voice clients will get re-anchored. A value of 'false' indicates the roamed voice clients re-anchoring is turned off for this WLAN.")


class _CLWlanMulticastInterfaceEnable_Type(TruthValue):
    """Custom type cLWlanMulticastInterfaceEnable based on TruthValue"""
    defaultValue = 2


_CLWlanMulticastInterfaceEnable_Type.__name__ = "TruthValue"
_CLWlanMulticastInterfaceEnable_Object = MibTableColumn
cLWlanMulticastInterfaceEnable = _CLWlanMulticastInterfaceEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 18),
    _CLWlanMulticastInterfaceEnable_Type()
)
cLWlanMulticastInterfaceEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanMulticastInterfaceEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanMulticastInterfaceEnable.setDescription("This object specifies whether multicast interface is enabled on the controller. A value of 'true' indicates that multicast interface feature is enabled and the interface represented by 'cLWlanMulticastInterface' would be used for the multicast traffic on this WLAN. A value of 'false' indicates that multicast interface feature is turned off for this WLAN.")


class _CLWlanMulticastInterface_Type(SnmpAdminString):
    """Custom type cLWlanMulticastInterface based on SnmpAdminString"""
    defaultValue = OctetString("default")


_CLWlanMulticastInterface_Type.__name__ = "SnmpAdminString"
_CLWlanMulticastInterface_Object = MibTableColumn
cLWlanMulticastInterface = _CLWlanMulticastInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 19),
    _CLWlanMulticastInterface_Type()
)
cLWlanMulticastInterface.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanMulticastInterface.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanMulticastInterface.setDescription("This object specifies the interface, which would be used for the multicast traffic for all the clients that are associated to this WLAN.")


class _CLWlanMulticastDirectEnable_Type(TruthValue):
    """Custom type cLWlanMulticastDirectEnable based on TruthValue"""
    defaultValue = 2


_CLWlanMulticastDirectEnable_Type.__name__ = "TruthValue"
_CLWlanMulticastDirectEnable_Object = MibTableColumn
cLWlanMulticastDirectEnable = _CLWlanMulticastDirectEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 20),
    _CLWlanMulticastDirectEnable_Type()
)
cLWlanMulticastDirectEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanMulticastDirectEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanMulticastDirectEnable.setDescription("This object specifies whether multicast direct is enabled on the controller for this WLAN. A value of 'true' indicates multicast direct is ON. A value of 'false' indicates multicast direct is turned off for this WLAN.")


class _CLWlanNACPostureSupport_Type(TruthValue):
    """Custom type cLWlanNACPostureSupport based on TruthValue"""
    defaultValue = 2


_CLWlanNACPostureSupport_Type.__name__ = "TruthValue"
_CLWlanNACPostureSupport_Object = MibTableColumn
cLWlanNACPostureSupport = _CLWlanNACPostureSupport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 21),
    _CLWlanNACPostureSupport_Type()
)
cLWlanNACPostureSupport.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanNACPostureSupport.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanNACPostureSupport.setDescription("This object is used to configure the NAC-Posture support for the WLAN. A value of 'true' indicates that the WLAN supports the NAC-Posture feature. A value of 'false' indicates that the WLAN does not support the NAC-Posture feature.")


class _CLWlanMaxClientsAccepted_Type(Unsigned32):
    """Custom type cLWlanMaxClientsAccepted based on Unsigned32"""
    defaultValue = 0


_CLWlanMaxClientsAccepted_Type.__name__ = "Unsigned32"
_CLWlanMaxClientsAccepted_Object = MibTableColumn
cLWlanMaxClientsAccepted = _CLWlanMaxClientsAccepted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 22),
    _CLWlanMaxClientsAccepted_Type()
)
cLWlanMaxClientsAccepted.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanMaxClientsAccepted.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanMaxClientsAccepted.setDescription("This object specifies the maximum number of client connection allowed for this WLAN. A value of 0 indicates that there is no limit on maximum allowed clients for this WLAN.")


class _CLWlanScanDeferPriority_Type(Bits):
    """Custom type cLWlanScanDeferPriority based on Bits"""
    defaultBinValue = "0000011"

    namedValues = NamedValues(
        *(("bit0", 0),
          ("bit1", 1),
          ("bit2", 2),
          ("bit3", 3),
          ("bit4", 4),
          ("bit5", 5),
          ("bit6", 6),
          ("bit7", 7))
    )

_CLWlanScanDeferPriority_Type.__name__ = "Bits"
_CLWlanScanDeferPriority_Object = MibTableColumn
cLWlanScanDeferPriority = _CLWlanScanDeferPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 23),
    _CLWlanScanDeferPriority_Type()
)
cLWlanScanDeferPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanScanDeferPriority.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanScanDeferPriority.setDescription("This object specifies the priority of packets that defer the off-channel scan. This is used in off-channel scanning to improve performance for medical devices using Radio Resource Management. Each bit represents a packet type for which off-channel scanning needs to be deferred. bit0 - Best effort. bit1 - Background bit2 - Spare bit3 - Excellent effort bit4 - Controlled load bit5 - Video, less than 100-ms latency and jitter bit6 - Voice, less than 10-ms latency and jitter bit7 - Network control")


class _CLWlanScanDeferTime_Type(Unsigned32):
    """Custom type cLWlanScanDeferTime based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 60000),
    )


_CLWlanScanDeferTime_Type.__name__ = "Unsigned32"
_CLWlanScanDeferTime_Object = MibTableColumn
cLWlanScanDeferTime = _CLWlanScanDeferTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 24),
    _CLWlanScanDeferTime_Type()
)
cLWlanScanDeferTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanScanDeferTime.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanScanDeferTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cLWlanScanDeferTime.setDescription("This object specifies the minimum number of milliseconds that must elapse without the appearance of a specified packet before the access point radios begin an off-channel scan.")


class _CLWlanLanSubType_Type(Integer32):
    """Custom type cLWlanLanSubType based on Integer32"""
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
        *(("wirelessLan", 1),
          ("guestLan", 2),
          ("remoteLan", 3),
          ("other", 4))
    )


_CLWlanLanSubType_Type.__name__ = "Integer32"
_CLWlanLanSubType_Object = MibTableColumn
cLWlanLanSubType = _CLWlanLanSubType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 25),
    _CLWlanLanSubType_Type()
)
cLWlanLanSubType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanLanSubType.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanLanSubType.setDescription("This object specifies the sub-type of the LAN created. This has to be congruent with cLWlanIswired. If cLWlanIswired is set to 'true', allowed values are guestLan(2) and remoteLan(3). If cLWlanIswired is set to 'false', allowed value is wirelessLan(1). A value of other(4) will be returned if it doesnt match any values defined here. This value is not configurable.")


class _CLWlanWebAuthOnMacFilterFailureEnabled_Type(TruthValue):
    """Custom type cLWlanWebAuthOnMacFilterFailureEnabled based on TruthValue"""
    defaultValue = 2


_CLWlanWebAuthOnMacFilterFailureEnabled_Type.__name__ = "TruthValue"
_CLWlanWebAuthOnMacFilterFailureEnabled_Object = MibTableColumn
cLWlanWebAuthOnMacFilterFailureEnabled = _CLWlanWebAuthOnMacFilterFailureEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 26),
    _CLWlanWebAuthOnMacFilterFailureEnabled_Type()
)
cLWlanWebAuthOnMacFilterFailureEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanWebAuthOnMacFilterFailureEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanWebAuthOnMacFilterFailureEnabled.setDescription("This object is used to configure the Web based authentication on Mac Filter failure support for the WLAN. A value of 'true' enables Web authentication on MAC filter failure for the WLAN. A value of 'false' disables Web authentication on MAC filter failure for the WLAN.")


class _CLWlanStaticIpTunnelingEnabled_Type(TruthValue):
    """Custom type cLWlanStaticIpTunnelingEnabled based on TruthValue"""
    defaultValue = 2


_CLWlanStaticIpTunnelingEnabled_Type.__name__ = "TruthValue"
_CLWlanStaticIpTunnelingEnabled_Object = MibTableColumn
cLWlanStaticIpTunnelingEnabled = _CLWlanStaticIpTunnelingEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 27),
    _CLWlanStaticIpTunnelingEnabled_Type()
)
cLWlanStaticIpTunnelingEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanStaticIpTunnelingEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanStaticIpTunnelingEnabled.setDescription("This object is used to configure the Static IP Tunneling of clients feature support for the WLAN. A value of 'true' enables static IP Tunneling of client for the WLAN. A value of 'false' disables static IP Tunneling of client for the WLAN.")


class _CLWlanKtsCacSupportEnabled_Type(TruthValue):
    """Custom type cLWlanKtsCacSupportEnabled based on TruthValue"""
    defaultValue = 2


_CLWlanKtsCacSupportEnabled_Type.__name__ = "TruthValue"
_CLWlanKtsCacSupportEnabled_Object = MibTableColumn
cLWlanKtsCacSupportEnabled = _CLWlanKtsCacSupportEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 28),
    _CLWlanKtsCacSupportEnabled_Type()
)
cLWlanKtsCacSupportEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanKtsCacSupportEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanKtsCacSupportEnabled.setDescription("This object is used to configure the KTS CAC support for the WLAN. A value of 'true' enables the KTS based CAC support for this wlan. A value of 'false' disables the KTS based CAC support for this wlan.")


class _CLWlanWifiDirectPolicyStatus_Type(Integer32):
    """Custom type cLWlanWifiDirectPolicyStatus based on Integer32"""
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
        *(("disable", 1),
          ("allow", 2),
          ("notAllow", 3),
          ("xconnectNotAllow", 4))
    )


_CLWlanWifiDirectPolicyStatus_Type.__name__ = "Integer32"
_CLWlanWifiDirectPolicyStatus_Object = MibTableColumn
cLWlanWifiDirectPolicyStatus = _CLWlanWifiDirectPolicyStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 29),
    _CLWlanWifiDirectPolicyStatus_Type()
)
cLWlanWifiDirectPolicyStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanWifiDirectPolicyStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanWifiDirectPolicyStatus.setDescription("This object is used to allow/disallow wi-fi direct clients to/from joining the infrastructure network. disable(1) - WFD is completely disabled. allow(2) - allow WFD clients notAllow(3) - controller rejects association request from WFD clients only if it has P2P IE with concurrency enabled. xconnectNotAllow(4) - controller rejects association request from WFD clients only if it has P2P IE with cross-connection enabled")


class _CLWlanWebAuthIPv6AclName_Type(SnmpAdminString):
    """Custom type cLWlanWebAuthIPv6AclName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanWebAuthIPv6AclName_Type.__name__ = "SnmpAdminString"
_CLWlanWebAuthIPv6AclName_Object = MibTableColumn
cLWlanWebAuthIPv6AclName = _CLWlanWebAuthIPv6AclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 30),
    _CLWlanWebAuthIPv6AclName_Type()
)
cLWlanWebAuthIPv6AclName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanWebAuthIPv6AclName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanWebAuthIPv6AclName.setDescription("This object represents the name of the Web Auth IPv6 ACL applied to this WLAN. If it is required to remove the ACL name for a WLAN, it should be set to 'none'. ACL's are applied in the following priority order - interfaces ACLs, WLAN ACLs, client ACLs.")


class _CLWlanHotSpot2Enabled_Type(TruthValue):
    """Custom type cLWlanHotSpot2Enabled based on TruthValue"""
    defaultValue = 2


_CLWlanHotSpot2Enabled_Type.__name__ = "TruthValue"
_CLWlanHotSpot2Enabled_Object = MibTableColumn
cLWlanHotSpot2Enabled = _CLWlanHotSpot2Enabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 31),
    _CLWlanHotSpot2Enabled_Type()
)
cLWlanHotSpot2Enabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanHotSpot2Enabled.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanHotSpot2Enabled.setDescription("This object represents the hotSpot2 feature for this WLAN. A value of 'true' enables the HotSpot2 for this wlan. A value of 'false' disables the HotSpot2 for this wlan.")


class _CLWlanMaxClientsAllowedPerRadio_Type(Unsigned32):
    """Custom type cLWlanMaxClientsAllowedPerRadio based on Unsigned32"""
    defaultValue = 200

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 200),
    )


_CLWlanMaxClientsAllowedPerRadio_Type.__name__ = "Unsigned32"
_CLWlanMaxClientsAllowedPerRadio_Object = MibTableColumn
cLWlanMaxClientsAllowedPerRadio = _CLWlanMaxClientsAllowedPerRadio_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 32),
    _CLWlanMaxClientsAllowedPerRadio_Type()
)
cLWlanMaxClientsAllowedPerRadio.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanMaxClientsAllowedPerRadio.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanMaxClientsAllowedPerRadio.setDescription("This object represents the maximum allowed clients per AP radio for a WLAN.")


class _CLWlanDhcpDeviceProfiling_Type(TruthValue):
    """Custom type cLWlanDhcpDeviceProfiling based on TruthValue"""
    defaultValue = 2


_CLWlanDhcpDeviceProfiling_Type.__name__ = "TruthValue"
_CLWlanDhcpDeviceProfiling_Object = MibTableColumn
cLWlanDhcpDeviceProfiling = _CLWlanDhcpDeviceProfiling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 33),
    _CLWlanDhcpDeviceProfiling_Type()
)
cLWlanDhcpDeviceProfiling.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanDhcpDeviceProfiling.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanDhcpDeviceProfiling.setDescription("This object specifies the status of DHCP Device Profiling feature for this WLAN. A value of 'true' enables DHCP Device Profiling on this wlan. A value of 'false' disables DHCP the Device Profiling on this wlan.")


class _CLWlanMacAuthOverDot1xEnabled_Type(TruthValue):
    """Custom type cLWlanMacAuthOverDot1xEnabled based on TruthValue"""
    defaultValue = 2


_CLWlanMacAuthOverDot1xEnabled_Type.__name__ = "TruthValue"
_CLWlanMacAuthOverDot1xEnabled_Object = MibTableColumn
cLWlanMacAuthOverDot1xEnabled = _CLWlanMacAuthOverDot1xEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 34),
    _CLWlanMacAuthOverDot1xEnabled_Type()
)
cLWlanMacAuthOverDot1xEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanMacAuthOverDot1xEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanMacAuthOverDot1xEnabled.setDescription("This object specifies the configuration state of authentication failover to Dot1x for the WLAN. A value of 'true' enables mac auth or dot1x for the WLAN. A value of 'false' disables mac auth or dot1x for the WLAN.")


class _CLWlanUserTimeout_Type(Unsigned32):
    """Custom type cLWlanUserTimeout based on Unsigned32"""
    defaultValue = 300


_CLWlanUserTimeout_Type.__name__ = "Unsigned32"
_CLWlanUserTimeout_Object = MibTableColumn
cLWlanUserTimeout = _CLWlanUserTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 35),
    _CLWlanUserTimeout_Type()
)
cLWlanUserTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanUserTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanUserTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cLWlanUserTimeout.setDescription("This object represents the timeout value of user for a WLAN.")


class _CLWlanUserIdleThreshold_Type(Unsigned32):
    """Custom type cLWlanUserIdleThreshold based on Unsigned32"""
    defaultValue = 0


_CLWlanUserIdleThreshold_Type.__name__ = "Unsigned32"
_CLWlanUserIdleThreshold_Object = MibTableColumn
cLWlanUserIdleThreshold = _CLWlanUserIdleThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 36),
    _CLWlanUserIdleThreshold_Type()
)
cLWlanUserIdleThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanUserIdleThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanUserIdleThreshold.setUnits("bytes")
if mibBuilder.loadTexts:
    cLWlanUserIdleThreshold.setDescription("This object represents the user idle threshold value in bytes for a WLAN.")


class _CLWlanHttpDeviceProfiling_Type(TruthValue):
    """Custom type cLWlanHttpDeviceProfiling based on TruthValue"""
    defaultValue = 2


_CLWlanHttpDeviceProfiling_Type.__name__ = "TruthValue"
_CLWlanHttpDeviceProfiling_Object = MibTableColumn
cLWlanHttpDeviceProfiling = _CLWlanHttpDeviceProfiling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 37),
    _CLWlanHttpDeviceProfiling_Type()
)
cLWlanHttpDeviceProfiling.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanHttpDeviceProfiling.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanHttpDeviceProfiling.setDescription("This object specifies the status of HTTP Device Profiling feature for this WLAN. A value of 'true' enables HTTP Device Profiling on this wlan. A value of 'false' disables the HTTP Device Profiling on this wlan.")


class _CLWlanHotSpotClearConfig_Type(Integer32):
    """Custom type cLWlanHotSpotClearConfig based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2))
    )


_CLWlanHotSpotClearConfig_Type.__name__ = "Integer32"
_CLWlanHotSpotClearConfig_Object = MibTableColumn
cLWlanHotSpotClearConfig = _CLWlanHotSpotClearConfig_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 38),
    _CLWlanHotSpotClearConfig_Type()
)
cLWlanHotSpotClearConfig.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanHotSpotClearConfig.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanHotSpotClearConfig.setDescription("This object is used to clear all the configuration related to HotSpot feature at WLAN level. A value of 'enable' would clear the configuration. When queries for the current value, always 'disable' would be returned.")


class _CLWlanRadiusAuthFourthServer_Type(DisplayString):
    """Custom type cLWlanRadiusAuthFourthServer based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 21),
    )


_CLWlanRadiusAuthFourthServer_Type.__name__ = "DisplayString"
_CLWlanRadiusAuthFourthServer_Object = MibTableColumn
cLWlanRadiusAuthFourthServer = _CLWlanRadiusAuthFourthServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 39),
    _CLWlanRadiusAuthFourthServer_Type()
)
cLWlanRadiusAuthFourthServer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanRadiusAuthFourthServer.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanRadiusAuthFourthServer.setDescription("This object specifies the Fourth Radius Authentication Server for this wlan.")


class _CLWlanRadiusAuthFifthServer_Type(DisplayString):
    """Custom type cLWlanRadiusAuthFifthServer based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 21),
    )


_CLWlanRadiusAuthFifthServer_Type.__name__ = "DisplayString"
_CLWlanRadiusAuthFifthServer_Object = MibTableColumn
cLWlanRadiusAuthFifthServer = _CLWlanRadiusAuthFifthServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 40),
    _CLWlanRadiusAuthFifthServer_Type()
)
cLWlanRadiusAuthFifthServer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanRadiusAuthFifthServer.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanRadiusAuthFifthServer.setDescription("This object specifies the Fifth Radius Authentication Server for this wlan.")


class _CLWlanRadiusAuthSixthServer_Type(DisplayString):
    """Custom type cLWlanRadiusAuthSixthServer based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 21),
    )


_CLWlanRadiusAuthSixthServer_Type.__name__ = "DisplayString"
_CLWlanRadiusAuthSixthServer_Object = MibTableColumn
cLWlanRadiusAuthSixthServer = _CLWlanRadiusAuthSixthServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 41),
    _CLWlanRadiusAuthSixthServer_Type()
)
cLWlanRadiusAuthSixthServer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanRadiusAuthSixthServer.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanRadiusAuthSixthServer.setDescription("This object specifies the Sixth Radius Authentication Server for this wlan.")


class _CLWlanRadiusAcctFourthServer_Type(DisplayString):
    """Custom type cLWlanRadiusAcctFourthServer based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 21),
    )


_CLWlanRadiusAcctFourthServer_Type.__name__ = "DisplayString"
_CLWlanRadiusAcctFourthServer_Object = MibTableColumn
cLWlanRadiusAcctFourthServer = _CLWlanRadiusAcctFourthServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 42),
    _CLWlanRadiusAcctFourthServer_Type()
)
cLWlanRadiusAcctFourthServer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanRadiusAcctFourthServer.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanRadiusAcctFourthServer.setDescription("This object specifies the Fourth Radius Accounting Server for this wlan.")


class _CLWlanRadiusAcctFifthServer_Type(DisplayString):
    """Custom type cLWlanRadiusAcctFifthServer based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 21),
    )


_CLWlanRadiusAcctFifthServer_Type.__name__ = "DisplayString"
_CLWlanRadiusAcctFifthServer_Object = MibTableColumn
cLWlanRadiusAcctFifthServer = _CLWlanRadiusAcctFifthServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 43),
    _CLWlanRadiusAcctFifthServer_Type()
)
cLWlanRadiusAcctFifthServer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanRadiusAcctFifthServer.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanRadiusAcctFifthServer.setDescription("This object specifies the Fifth Radius Accounting Server for this wlan.")


class _CLWlanRadiusAcctSixthServer_Type(DisplayString):
    """Custom type cLWlanRadiusAcctSixthServer based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 21),
    )


_CLWlanRadiusAcctSixthServer_Type.__name__ = "DisplayString"
_CLWlanRadiusAcctSixthServer_Object = MibTableColumn
cLWlanRadiusAcctSixthServer = _CLWlanRadiusAcctSixthServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 44),
    _CLWlanRadiusAcctSixthServer_Type()
)
cLWlanRadiusAcctSixthServer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanRadiusAcctSixthServer.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanRadiusAcctSixthServer.setDescription("This object specifies the Sixth Radius Accounting Server for this wlan.")


class _CLWlanSelfAnchorEnabled_Type(TruthValue):
    """Custom type cLWlanSelfAnchorEnabled based on TruthValue"""
    defaultValue = 2


_CLWlanSelfAnchorEnabled_Type.__name__ = "TruthValue"
_CLWlanSelfAnchorEnabled_Object = MibTableColumn
cLWlanSelfAnchorEnabled = _CLWlanSelfAnchorEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 64),
    _CLWlanSelfAnchorEnabled_Type()
)
cLWlanSelfAnchorEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanSelfAnchorEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanSelfAnchorEnabled.setDescription("This object specifies whether self anchoring is enabled for the wlan.")


class _CLWlanUniversalAdmin_Type(TruthValue):
    """Custom type cLWlanUniversalAdmin based on TruthValue"""
    defaultValue = 2


_CLWlanUniversalAdmin_Type.__name__ = "TruthValue"
_CLWlanUniversalAdmin_Object = MibTableColumn
cLWlanUniversalAdmin = _CLWlanUniversalAdmin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 65),
    _CLWlanUniversalAdmin_Type()
)
cLWlanUniversalAdmin.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanUniversalAdmin.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanUniversalAdmin.setDescription("This object allows universal admin mode. to be enabled on a 802.1X/WPA/WPA2 secured WLAN.")


class _CLWlan11acMuMimoEnabled_Type(TruthValue):
    """Custom type cLWlan11acMuMimoEnabled based on TruthValue"""
    defaultValue = 2


_CLWlan11acMuMimoEnabled_Type.__name__ = "TruthValue"
_CLWlan11acMuMimoEnabled_Object = MibTableColumn
cLWlan11acMuMimoEnabled = _CLWlan11acMuMimoEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 66),
    _CLWlan11acMuMimoEnabled_Type()
)
cLWlan11acMuMimoEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11acMuMimoEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11acMuMimoEnabled.setDescription("This object is used to configure 11ac Mu Mimo mode for the WLAN. A value of 'true' enables Mu Mimo mode for the WLAN. A value of 'false' disables Mu Mimo mode for the WLAN.")


class _CLWlan11vDisassocImmiEnable_Type(TruthValue):
    """Custom type cLWlan11vDisassocImmiEnable based on TruthValue"""
    defaultValue = 2


_CLWlan11vDisassocImmiEnable_Type.__name__ = "TruthValue"
_CLWlan11vDisassocImmiEnable_Object = MibTableColumn
cLWlan11vDisassocImmiEnable = _CLWlan11vDisassocImmiEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 67),
    _CLWlan11vDisassocImmiEnable_Type()
)
cLWlan11vDisassocImmiEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11vDisassocImmiEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11vDisassocImmiEnable.setDescription("This object indicates whether 11v BSS Transition Disassociation Imminent is enabled on the controller for this WLAN. A value of 'true' indicates Disassociation Imminent is enabled for the WLAN. A value of 'false' indicates Disassociation Imminent is disabled for the WLAN.")


class _CLWlan11vDisassocTimer_Type(Unsigned32):
    """Custom type cLWlan11vDisassocTimer based on Unsigned32"""
    defaultValue = 200


_CLWlan11vDisassocTimer_Type.__name__ = "Unsigned32"
_CLWlan11vDisassocTimer_Object = MibTableColumn
cLWlan11vDisassocTimer = _CLWlan11vDisassocTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 73),
    _CLWlan11vDisassocTimer_Type()
)
cLWlan11vDisassocTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLWlan11vDisassocTimer.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11vDisassocTimer.setUnits("Target Beacons Transmission Times")
if mibBuilder.loadTexts:
    cLWlan11vDisassocTimer.setDescription("This object indicates 11v BSS Transition Disassociation Imminent timer for this WLAN.")


class _CLWlan11vOpRoamDisassocTimer_Type(Unsigned32):
    """Custom type cLWlan11vOpRoamDisassocTimer based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 40),
    )


_CLWlan11vOpRoamDisassocTimer_Type.__name__ = "Unsigned32"
_CLWlan11vOpRoamDisassocTimer_Object = MibTableColumn
cLWlan11vOpRoamDisassocTimer = _CLWlan11vOpRoamDisassocTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 74),
    _CLWlan11vOpRoamDisassocTimer_Type()
)
cLWlan11vOpRoamDisassocTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLWlan11vOpRoamDisassocTimer.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11vOpRoamDisassocTimer.setUnits("Target Beacon Transmission Times")
if mibBuilder.loadTexts:
    cLWlan11vOpRoamDisassocTimer.setDescription("This object indicates 11v BSS Transition Optimized Roaming Disassociation Imminent timer for this WLAN.")


class _CLWlan11kAssistedRoamingEnable_Type(TruthValue):
    """Custom type cLWlan11kAssistedRoamingEnable based on TruthValue"""
    defaultValue = 2


_CLWlan11kAssistedRoamingEnable_Type.__name__ = "TruthValue"
_CLWlan11kAssistedRoamingEnable_Object = MibTableColumn
cLWlan11kAssistedRoamingEnable = _CLWlan11kAssistedRoamingEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 84),
    _CLWlan11kAssistedRoamingEnable_Type()
)
cLWlan11kAssistedRoamingEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11kAssistedRoamingEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11kAssistedRoamingEnable.setDescription("This object specifies whether 11k Assisted Roaming Prediction Optimization is enabled on the controller for this WLAN. A value of 'true' enables 11k Assisted Roaming Prediction A value of 'false' disables 11k Assisted Roaming Prediction")


class _CLWlan11kNeighborListEnable_Type(TruthValue):
    """Custom type cLWlan11kNeighborListEnable based on TruthValue"""
    defaultValue = 1


_CLWlan11kNeighborListEnable_Type.__name__ = "TruthValue"
_CLWlan11kNeighborListEnable_Object = MibTableColumn
cLWlan11kNeighborListEnable = _CLWlan11kNeighborListEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 85),
    _CLWlan11kNeighborListEnable_Type()
)
cLWlan11kNeighborListEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11kNeighborListEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11kNeighborListEnable.setDescription("This object specifies whether 11k Neighbor List is enabled on the controller for this WLAN. A value of 'true' enables 11k Neighbor list A value of 'false' disables 11k Neighbor list")


class _CLWlan11kDualbandNeigListEnable_Type(TruthValue):
    """Custom type cLWlan11kDualbandNeigListEnable based on TruthValue"""
    defaultValue = 2


_CLWlan11kDualbandNeigListEnable_Type.__name__ = "TruthValue"
_CLWlan11kDualbandNeigListEnable_Object = MibTableColumn
cLWlan11kDualbandNeigListEnable = _CLWlan11kDualbandNeigListEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 86),
    _CLWlan11kDualbandNeigListEnable_Type()
)
cLWlan11kDualbandNeigListEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11kDualbandNeigListEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11kDualbandNeigListEnable.setDescription("This object specifies whether 11k Neighbor List Dual Band is enabled on the controller for this WLAN. A value of 'true' enables 11k Neighbor list dual band A value of 'false' disables 11k Neighbor list dual band")


class _CLWlan11vDMSEnable_Type(TruthValue):
    """Custom type cLWlan11vDMSEnable based on TruthValue"""
    defaultValue = 1


_CLWlan11vDMSEnable_Type.__name__ = "TruthValue"
_CLWlan11vDMSEnable_Object = MibTableColumn
cLWlan11vDMSEnable = _CLWlan11vDMSEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 87),
    _CLWlan11vDMSEnable_Type()
)
cLWlan11vDMSEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11vDMSEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11vDMSEnable.setDescription("This object specifies whether 11v Directed Multicast Service is enabled on the controller for this WLAN. A value of 'true' indicates that 11v Directed Multicast Service is enabled. A value of 'false' indicates that 11v Directed Multicast Service is disabled.")


class _CLWlan11vBssTransEnable_Type(TruthValue):
    """Custom type cLWlan11vBssTransEnable based on TruthValue"""
    defaultValue = 2


_CLWlan11vBssTransEnable_Type.__name__ = "TruthValue"
_CLWlan11vBssTransEnable_Object = MibTableColumn
cLWlan11vBssTransEnable = _CLWlan11vBssTransEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 93),
    _CLWlan11vBssTransEnable_Type()
)
cLWlan11vBssTransEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11vBssTransEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11vBssTransEnable.setDescription("This object indicates whether 11v BSS Transition is enabled on the controller for this WLAN. A value of 'true' indicates BSS Transition is enabled for the WLAN. A value of 'false' indicates BSS Transition is disabled for the WLAN.")


class _CLWlanEapProfileName_Type(SnmpAdminString):
    """Custom type cLWlanEapProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanEapProfileName_Type.__name__ = "SnmpAdminString"
_CLWlanEapProfileName_Object = MibTableColumn
cLWlanEapProfileName = _CLWlanEapProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 96),
    _CLWlanEapProfileName_Type()
)
cLWlanEapProfileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanEapProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanEapProfileName.setDescription("This object specifies the Eap profile name configured for this WLAN.")


class _CLWlanSetEapProfileName_Type(TruthValue):
    """Custom type cLWlanSetEapProfileName based on TruthValue"""
    defaultValue = 2


_CLWlanSetEapProfileName_Type.__name__ = "TruthValue"
_CLWlanSetEapProfileName_Object = MibTableColumn
cLWlanSetEapProfileName = _CLWlanSetEapProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 97),
    _CLWlanSetEapProfileName_Type()
)
cLWlanSetEapProfileName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanSetEapProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanSetEapProfileName.setDescription("This object specifies whether eap profile name is set or not on the controller for this WLAN. A value of 'true' specifies eap profile name is set A value of 'false' specifies eap profile name is not set")


class _CLWlanMaxClientsAllowedPerAP_Type(Unsigned32):
    """Custom type cLWlanMaxClientsAllowedPerAP based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 400),
    )


_CLWlanMaxClientsAllowedPerAP_Type.__name__ = "Unsigned32"
_CLWlanMaxClientsAllowedPerAP_Object = MibTableColumn
cLWlanMaxClientsAllowedPerAP = _CLWlanMaxClientsAllowedPerAP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 98),
    _CLWlanMaxClientsAllowedPerAP_Type()
)
cLWlanMaxClientsAllowedPerAP.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanMaxClientsAllowedPerAP.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanMaxClientsAllowedPerAP.setDescription("This object represents the maximum allowed clients per AP radio for a WLAN.")


class _CLWlanMdnsMode_Type(Integer32):
    """Custom type cLWlanMdnsMode based on Integer32"""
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


_CLWlanMdnsMode_Type.__name__ = "Integer32"
_CLWlanMdnsMode_Object = MibTableColumn
cLWlanMdnsMode = _CLWlanMdnsMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 99),
    _CLWlanMdnsMode_Type()
)
cLWlanMdnsMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanMdnsMode.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanMdnsMode.setDescription("This object represents the mdns mode of the WLAN 0 indicates WLAN is in Bridge mode for mDNS packets 1 indicates WLAN is is Drop mode for mdns packets 2 indicates WLAN is in Gateway mode for mDNS packets")


class _CLWlanOpportunisticKeyCaching_Type(TruthValue):
    """Custom type cLWlanOpportunisticKeyCaching based on TruthValue"""
    defaultValue = 1


_CLWlanOpportunisticKeyCaching_Type.__name__ = "TruthValue"
_CLWlanOpportunisticKeyCaching_Object = MibTableColumn
cLWlanOpportunisticKeyCaching = _CLWlanOpportunisticKeyCaching_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 1, 1, 100),
    _CLWlanOpportunisticKeyCaching_Type()
)
cLWlanOpportunisticKeyCaching.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanOpportunisticKeyCaching.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanOpportunisticKeyCaching.setDescription("This object specifies whether Oppurtunistic Key Caching is set or not on the controller for this WLAN. A value of 'true' specifies Oppurtunistic Key Caching is set A value of 'false' specifies Oppurtunistic Key Caching is not set")
_CLWlanConfigClientTable_Object = MibTable
cLWlanConfigClientTable = _CLWlanConfigClientTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cLWlanConfigClientTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanConfigClientTable.setDescription("This table represents the WLAN configuration for the 802.11 wireless clients that are associated with the APs that have joined this controller. The creation of a new row in cLWlanConfigTable, through an explicit network management action, results in creation of an entry in this table. Similarly, deletion of a row in cLWlanConfigTable through user action causes the deletion of corresponding row in this table. This table has an one-to-one relationship with cLWlanConfigTable. There exists an entry in this table for each corresponding entry in the cLWlanConfigTable.")
_CLWlanConfigClientEntry_Object = MibTableRow
cLWlanConfigClientEntry = _CLWlanConfigClientEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 2, 1)
)
cLWlanConfigClientEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanIndex"),
)
if mibBuilder.loadTexts:
    cLWlanConfigClientEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanConfigClientEntry.setDescription("Each entry represents a conceptual row in this table and provides the information about the clients associated on the WLAN, uniquely identified by the cLWlanIndex.")


class _CLWlanClientAclName_Type(DisplayString):
    """Custom type cLWlanClientAclName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanClientAclName_Type.__name__ = "DisplayString"
_CLWlanClientAclName_Object = MibTableColumn
cLWlanClientAclName = _CLWlanClientAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 2, 1, 1),
    _CLWlanClientAclName_Type()
)
cLWlanClientAclName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanClientAclName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanClientAclName.setDescription("This object represents the name of the ACL applied to this WLAN. If it is required to remove the ACL name for a WLAN, it should be set to 'none'. ACL's are applied in the following priority order - interfaces ACLs, WLAN ACLs, client ACLs.")


class _CLWlanP2PBlocking_Type(Integer32):
    """Custom type cLWlanP2PBlocking based on Integer32"""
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
        *(("disable", 1),
          ("drop", 2),
          ("forwardUp", 3),
          ("allowPvtGrp", 4))
    )


_CLWlanP2PBlocking_Type.__name__ = "Integer32"
_CLWlanP2PBlocking_Object = MibTableColumn
cLWlanP2PBlocking = _CLWlanP2PBlocking_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 2, 1, 2),
    _CLWlanP2PBlocking_Type()
)
cLWlanP2PBlocking.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanP2PBlocking.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanP2PBlocking.setDescription("This object represents per WLAN peer-to-peer blocking behavior on controller. Peer-to-peer blocking means traffic between two clients on same VLAN will not be bridged. disable : Peer-to-peer blocking is disabled and traffic is bridged locally within the controller. drop : The packet will be discarded. forwardUp : The packet will be forwarded on the upstream VLAN. The device 'north' of the controller can then make the decision about what to do with the packet. allowPvtGrp : The packet will be bridged if both source and destination have same 'ipsk-tag', if mac-filtering is disabled the packet will be discarded.")


class _CLWlanClientIPv6AclName_Type(DisplayString):
    """Custom type cLWlanClientIPv6AclName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanClientIPv6AclName_Type.__name__ = "DisplayString"
_CLWlanClientIPv6AclName_Object = MibTableColumn
cLWlanClientIPv6AclName = _CLWlanClientIPv6AclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 2, 1, 3),
    _CLWlanClientIPv6AclName_Type()
)
cLWlanClientIPv6AclName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanClientIPv6AclName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanClientIPv6AclName.setDescription("This object represents the name of the IPv6 ACL applied to this WLAN. If it is required to remove the ACL name for a WLAN, it should be set to 'none'. ACL's are applied in the following priority order - interfaces ACLs, WLAN ACLs, client ACLs.")
_CLWlanConfigQosTable_Object = MibTable
cLWlanConfigQosTable = _CLWlanConfigQosTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cLWlanConfigQosTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanConfigQosTable.setDescription("This table represents the QoS configuration for the WLAN. The creation of a new row in cLWlanConfigTable, through an explicit network management action, results in creation of an entry in this table. Similarly, deletion of a row in cLWlanConfigTable through user action causes the deletion of corresponding row in this table. This table has an one-to-one relationship with cLWlanConfigTable. There exists an entry in this table for each corresponding entry in the cLWlanConfigTable.")
_CLWlanConfigQosEntry_Object = MibTableRow
cLWlanConfigQosEntry = _CLWlanConfigQosEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1)
)
cLWlanConfigQosEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanIndex"),
)
if mibBuilder.loadTexts:
    cLWlanConfigQosEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanConfigQosEntry.setDescription("Each entry represents a conceptual row in this table and provides the information about the QoS parameters on the WLAN, uniquely identified by the cLWlanIndex.")
_CLWlanClientDSAverageDataRate_Type = Unsigned32
_CLWlanClientDSAverageDataRate_Object = MibTableColumn
cLWlanClientDSAverageDataRate = _CLWlanClientDSAverageDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 1),
    _CLWlanClientDSAverageDataRate_Type()
)
cLWlanClientDSAverageDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanClientDSAverageDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanClientDSAverageDataRate.setDescription("This object specifies Average Data Rate per user on downstream. Value of 0 indicates the feature is disabled.")
_CLWlanClientUSAverageDataRate_Type = Unsigned32
_CLWlanClientUSAverageDataRate_Object = MibTableColumn
cLWlanClientUSAverageDataRate = _CLWlanClientUSAverageDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 2),
    _CLWlanClientUSAverageDataRate_Type()
)
cLWlanClientUSAverageDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanClientUSAverageDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanClientUSAverageDataRate.setDescription("This object specifies Average Data Rate per user on upstream. Value of 0 indicates the feature is disabled.")
_CLWlanClientDSBurstDataRate_Type = Unsigned32
_CLWlanClientDSBurstDataRate_Object = MibTableColumn
cLWlanClientDSBurstDataRate = _CLWlanClientDSBurstDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 3),
    _CLWlanClientDSBurstDataRate_Type()
)
cLWlanClientDSBurstDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanClientDSBurstDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanClientDSBurstDataRate.setDescription("This object specifies Burst Data Rate per user on downstream. Value of 0 indicates the feature is disabled.")
_CLWlanClientUSBurstDataRate_Type = Unsigned32
_CLWlanClientUSBurstDataRate_Object = MibTableColumn
cLWlanClientUSBurstDataRate = _CLWlanClientUSBurstDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 4),
    _CLWlanClientUSBurstDataRate_Type()
)
cLWlanClientUSBurstDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanClientUSBurstDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanClientUSBurstDataRate.setDescription("This object specifies Burst Data Rate per user on upstream. Value of 0 indicates the feature is disabled.")
_CLWlanClientDSAvgRealTimeDataRate_Type = Unsigned32
_CLWlanClientDSAvgRealTimeDataRate_Object = MibTableColumn
cLWlanClientDSAvgRealTimeDataRate = _CLWlanClientDSAvgRealTimeDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 5),
    _CLWlanClientDSAvgRealTimeDataRate_Type()
)
cLWlanClientDSAvgRealTimeDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanClientDSAvgRealTimeDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanClientDSAvgRealTimeDataRate.setDescription("This object specifies average real time Data Rate per user on downstream. Value of 0 indicates the feature is disabled.")
_CLWlanClientUSAvgRealTimeDataRate_Type = Unsigned32
_CLWlanClientUSAvgRealTimeDataRate_Object = MibTableColumn
cLWlanClientUSAvgRealTimeDataRate = _CLWlanClientUSAvgRealTimeDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 6),
    _CLWlanClientUSAvgRealTimeDataRate_Type()
)
cLWlanClientUSAvgRealTimeDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanClientUSAvgRealTimeDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanClientUSAvgRealTimeDataRate.setDescription("This object specifies average real time Data Rate per user on upstream. Value of 0 indicates the feature is disabled.")
_CLWlanClientDSBurstRealTimeDataRate_Type = Unsigned32
_CLWlanClientDSBurstRealTimeDataRate_Object = MibTableColumn
cLWlanClientDSBurstRealTimeDataRate = _CLWlanClientDSBurstRealTimeDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 7),
    _CLWlanClientDSBurstRealTimeDataRate_Type()
)
cLWlanClientDSBurstRealTimeDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanClientDSBurstRealTimeDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanClientDSBurstRealTimeDataRate.setDescription("This object specifies burst real time Data Rate per user on downstream. Value of 0 indicates the feature is disabled.")
_CLWlanClientUSBurstRealTimeDataRate_Type = Unsigned32
_CLWlanClientUSBurstRealTimeDataRate_Object = MibTableColumn
cLWlanClientUSBurstRealTimeDataRate = _CLWlanClientUSBurstRealTimeDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 8),
    _CLWlanClientUSBurstRealTimeDataRate_Type()
)
cLWlanClientUSBurstRealTimeDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanClientUSBurstRealTimeDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanClientUSBurstRealTimeDataRate.setDescription("This object specifies burst real time Data Rate per user on upstream. Value of 0 indicates the feature is disabled.")
_CLWlanSsidDSAverageDataRate_Type = Unsigned32
_CLWlanSsidDSAverageDataRate_Object = MibTableColumn
cLWlanSsidDSAverageDataRate = _CLWlanSsidDSAverageDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 9),
    _CLWlanSsidDSAverageDataRate_Type()
)
cLWlanSsidDSAverageDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanSsidDSAverageDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanSsidDSAverageDataRate.setDescription("This object specifies Average Data Rate per user on downstream. Value of 0 indicates the feature is disabled.")
_CLWlanSsidUSAverageDataRate_Type = Unsigned32
_CLWlanSsidUSAverageDataRate_Object = MibTableColumn
cLWlanSsidUSAverageDataRate = _CLWlanSsidUSAverageDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 10),
    _CLWlanSsidUSAverageDataRate_Type()
)
cLWlanSsidUSAverageDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanSsidUSAverageDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanSsidUSAverageDataRate.setDescription("This object specifies Average Data Rate per user on upstream. Value of 0 indicates the feature is disabled.")
_CLWlanSsidDSBurstDataRate_Type = Unsigned32
_CLWlanSsidDSBurstDataRate_Object = MibTableColumn
cLWlanSsidDSBurstDataRate = _CLWlanSsidDSBurstDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 11),
    _CLWlanSsidDSBurstDataRate_Type()
)
cLWlanSsidDSBurstDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanSsidDSBurstDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanSsidDSBurstDataRate.setDescription("This object specifies Burst Data Rate per user on downstream. Value of 0 indicates the feature is disabled.")
_CLWlanSsidUSBurstDataRate_Type = Unsigned32
_CLWlanSsidUSBurstDataRate_Object = MibTableColumn
cLWlanSsidUSBurstDataRate = _CLWlanSsidUSBurstDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 12),
    _CLWlanSsidUSBurstDataRate_Type()
)
cLWlanSsidUSBurstDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanSsidUSBurstDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanSsidUSBurstDataRate.setDescription("This object specifies Burst Data Rate per user on upstream. Value of 0 indicates the feature is disabled.")
_CLWlanSsidDSAvgRealTimeDataRate_Type = Unsigned32
_CLWlanSsidDSAvgRealTimeDataRate_Object = MibTableColumn
cLWlanSsidDSAvgRealTimeDataRate = _CLWlanSsidDSAvgRealTimeDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 13),
    _CLWlanSsidDSAvgRealTimeDataRate_Type()
)
cLWlanSsidDSAvgRealTimeDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanSsidDSAvgRealTimeDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanSsidDSAvgRealTimeDataRate.setDescription("This object specifies average real time Data Rate per user on downstream. Value of 0 indicates the feature is disabled.")
_CLWlanSsidUSAvgRealTimeDataRate_Type = Unsigned32
_CLWlanSsidUSAvgRealTimeDataRate_Object = MibTableColumn
cLWlanSsidUSAvgRealTimeDataRate = _CLWlanSsidUSAvgRealTimeDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 14),
    _CLWlanSsidUSAvgRealTimeDataRate_Type()
)
cLWlanSsidUSAvgRealTimeDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanSsidUSAvgRealTimeDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanSsidUSAvgRealTimeDataRate.setDescription("This object specifies average real time Data Rate per user on upstream. Value of 0 indicates the feature is disabled.")
_CLWlanSsidDSBurstRealTimeDataRate_Type = Unsigned32
_CLWlanSsidDSBurstRealTimeDataRate_Object = MibTableColumn
cLWlanSsidDSBurstRealTimeDataRate = _CLWlanSsidDSBurstRealTimeDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 15),
    _CLWlanSsidDSBurstRealTimeDataRate_Type()
)
cLWlanSsidDSBurstRealTimeDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanSsidDSBurstRealTimeDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanSsidDSBurstRealTimeDataRate.setDescription("This object specifies burst real time Data Rate per user on downstream. Value of 0 indicates the feature is disabled.")
_CLWlanSsidUSBurstRealTimeDataRate_Type = Unsigned32
_CLWlanSsidUSBurstRealTimeDataRate_Object = MibTableColumn
cLWlanSsidUSBurstRealTimeDataRate = _CLWlanSsidUSBurstRealTimeDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 16),
    _CLWlanSsidUSBurstRealTimeDataRate_Type()
)
cLWlanSsidUSBurstRealTimeDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanSsidUSBurstRealTimeDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanSsidUSBurstRealTimeDataRate.setDescription("This object specifies burst real time Data Rate per user on upstream. Value of 0 indicates the feature is disabled.")
_CLWlanWlanDSAverageDataRate_Type = Unsigned32
_CLWlanWlanDSAverageDataRate_Object = MibTableColumn
cLWlanWlanDSAverageDataRate = _CLWlanWlanDSAverageDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 17),
    _CLWlanWlanDSAverageDataRate_Type()
)
cLWlanWlanDSAverageDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanWlanDSAverageDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanWlanDSAverageDataRate.setUnits("kbytes")
if mibBuilder.loadTexts:
    cLWlanWlanDSAverageDataRate.setDescription("This object specifies average data rate per wlan on downstream. Value of 0 indicates that feature is disabled.")
_CLWlanWlanUSAverageDataRate_Type = Unsigned32
_CLWlanWlanUSAverageDataRate_Object = MibTableColumn
cLWlanWlanUSAverageDataRate = _CLWlanWlanUSAverageDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 18),
    _CLWlanWlanUSAverageDataRate_Type()
)
cLWlanWlanUSAverageDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanWlanUSAverageDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanWlanUSAverageDataRate.setUnits("kbytes")
if mibBuilder.loadTexts:
    cLWlanWlanUSAverageDataRate.setDescription("This object specifies average data rate per wlan on upstream. Value of 0 indicates that feature is disabled.")
_CLWlanWlanDSBurstDataRate_Type = Unsigned32
_CLWlanWlanDSBurstDataRate_Object = MibTableColumn
cLWlanWlanDSBurstDataRate = _CLWlanWlanDSBurstDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 19),
    _CLWlanWlanDSBurstDataRate_Type()
)
cLWlanWlanDSBurstDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanWlanDSBurstDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanWlanDSBurstDataRate.setUnits("kbytes")
if mibBuilder.loadTexts:
    cLWlanWlanDSBurstDataRate.setDescription("This object specifies burst data rate per wlan on downstream. Value of 0 indicates that feature is disabled.")
_CLWlanWlanUSBurstDataRate_Type = Unsigned32
_CLWlanWlanUSBurstDataRate_Object = MibTableColumn
cLWlanWlanUSBurstDataRate = _CLWlanWlanUSBurstDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 20),
    _CLWlanWlanUSBurstDataRate_Type()
)
cLWlanWlanUSBurstDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanWlanUSBurstDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanWlanUSBurstDataRate.setUnits("kbytes")
if mibBuilder.loadTexts:
    cLWlanWlanUSBurstDataRate.setDescription("This object specifies burst data rate per wlan on upstream. Value of 0 indicates that feature is disabled.")
_CLWlanWlanDSAvgRealTimeDataRate_Type = Unsigned32
_CLWlanWlanDSAvgRealTimeDataRate_Object = MibTableColumn
cLWlanWlanDSAvgRealTimeDataRate = _CLWlanWlanDSAvgRealTimeDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 21),
    _CLWlanWlanDSAvgRealTimeDataRate_Type()
)
cLWlanWlanDSAvgRealTimeDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanWlanDSAvgRealTimeDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanWlanDSAvgRealTimeDataRate.setUnits("kbytes")
if mibBuilder.loadTexts:
    cLWlanWlanDSAvgRealTimeDataRate.setDescription("This object specifies average real time data rate per wlan on downstream. Value of 0 indicates that feature is disabled.")
_CLWlanWlanUSAvgRealTimeDataRate_Type = Unsigned32
_CLWlanWlanUSAvgRealTimeDataRate_Object = MibTableColumn
cLWlanWlanUSAvgRealTimeDataRate = _CLWlanWlanUSAvgRealTimeDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 22),
    _CLWlanWlanUSAvgRealTimeDataRate_Type()
)
cLWlanWlanUSAvgRealTimeDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanWlanUSAvgRealTimeDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanWlanUSAvgRealTimeDataRate.setUnits("kbytes")
if mibBuilder.loadTexts:
    cLWlanWlanUSAvgRealTimeDataRate.setDescription("This object specifies average real time data rate per wlan on upstream. Value of 0 indicates that feature is disabled.")
_CLWlanWlanDSBurstRealTimeDataRate_Type = Unsigned32
_CLWlanWlanDSBurstRealTimeDataRate_Object = MibTableColumn
cLWlanWlanDSBurstRealTimeDataRate = _CLWlanWlanDSBurstRealTimeDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 23),
    _CLWlanWlanDSBurstRealTimeDataRate_Type()
)
cLWlanWlanDSBurstRealTimeDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanWlanDSBurstRealTimeDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanWlanDSBurstRealTimeDataRate.setUnits("kbytes")
if mibBuilder.loadTexts:
    cLWlanWlanDSBurstRealTimeDataRate.setDescription("This object specifies burst real time data rate per wlan on downstream. Value of 0 indicates that feature is disabled.")
_CLWlanWlanUSBurstRealTimeDataRate_Type = Unsigned32
_CLWlanWlanUSBurstRealTimeDataRate_Object = MibTableColumn
cLWlanWlanUSBurstRealTimeDataRate = _CLWlanWlanUSBurstRealTimeDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 3, 1, 24),
    _CLWlanWlanUSBurstRealTimeDataRate_Type()
)
cLWlanWlanUSBurstRealTimeDataRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanWlanUSBurstRealTimeDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanWlanUSBurstRealTimeDataRate.setUnits("kbytes")
if mibBuilder.loadTexts:
    cLWlanWlanUSBurstRealTimeDataRate.setDescription("This object specifies burst real time data rate per wlan on upstream. Value of 0 indicates that feature is disabled.")
_CLWlanConfigIosTable_Object = MibTable
cLWlanConfigIosTable = _CLWlanConfigIosTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cLWlanConfigIosTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanConfigIosTable.setDescription("This table represents the WLAN configuration for IOS profiles configured on the switch. The creation of a new row in cLWlanConfigTable, through an explicit network management action, results in creation of an entry in this table. Similarly, deletion of a row in cLWlanConfigTable through user action causes the deletion of corresponding row in this table. This table has an one-to-one relationship with cLWlanConfigTable. There exists an entry in this table for each corresponding entry in the cLWlanConfigTable.")
_CLWlanConfigIosEntry_Object = MibTableRow
cLWlanConfigIosEntry = _CLWlanConfigIosEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 4, 1)
)
cLWlanConfigIosEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanIndex"),
)
if mibBuilder.loadTexts:
    cLWlanConfigIosEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanConfigIosEntry.setDescription("Each entry represents a conceptual row in this table and provides the information about the clients associated on the WLAN, uniquely identified by the cLWlanIndex.")


class _CLWlanIosAccountingMethodListName_Type(SnmpAdminString):
    """Custom type cLWlanIosAccountingMethodListName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanIosAccountingMethodListName_Type.__name__ = "SnmpAdminString"
_CLWlanIosAccountingMethodListName_Object = MibTableColumn
cLWlanIosAccountingMethodListName = _CLWlanIosAccountingMethodListName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 4, 1, 1),
    _CLWlanIosAccountingMethodListName_Type()
)
cLWlanIosAccountingMethodListName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanIosAccountingMethodListName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanIosAccountingMethodListName.setDescription("This object represents the method list name used for accounting on this WLAN.")


class _CLWlanIosAuthenticationMethodListName_Type(SnmpAdminString):
    """Custom type cLWlanIosAuthenticationMethodListName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanIosAuthenticationMethodListName_Type.__name__ = "SnmpAdminString"
_CLWlanIosAuthenticationMethodListName_Object = MibTableColumn
cLWlanIosAuthenticationMethodListName = _CLWlanIosAuthenticationMethodListName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 4, 1, 2),
    _CLWlanIosAuthenticationMethodListName_Type()
)
cLWlanIosAuthenticationMethodListName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanIosAuthenticationMethodListName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanIosAuthenticationMethodListName.setDescription("This object represents the method list name used for 802.1x authentication on this WLAN. This could be LDAP, RADIUS, LOCAL AUTH.")


class _CLWlanIosMacFilteringMethodListName_Type(SnmpAdminString):
    """Custom type cLWlanIosMacFilteringMethodListName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanIosMacFilteringMethodListName_Type.__name__ = "SnmpAdminString"
_CLWlanIosMacFilteringMethodListName_Object = MibTableColumn
cLWlanIosMacFilteringMethodListName = _CLWlanIosMacFilteringMethodListName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 4, 1, 3),
    _CLWlanIosMacFilteringMethodListName_Type()
)
cLWlanIosMacFilteringMethodListName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanIosMacFilteringMethodListName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanIosMacFilteringMethodListName.setDescription("This object represents the method list name used for mac filtering on this WLAN.")


class _CLWlanIosWebAuthMethodListName_Type(SnmpAdminString):
    """Custom type cLWlanIosWebAuthMethodListName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanIosWebAuthMethodListName_Type.__name__ = "SnmpAdminString"
_CLWlanIosWebAuthMethodListName_Object = MibTableColumn
cLWlanIosWebAuthMethodListName = _CLWlanIosWebAuthMethodListName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 4, 1, 4),
    _CLWlanIosWebAuthMethodListName_Type()
)
cLWlanIosWebAuthMethodListName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanIosWebAuthMethodListName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanIosWebAuthMethodListName.setDescription("This object represents the method list name used for WEB AUTH on this WLAN.")


class _CLWlanIosQosUpStreamProfileName_Type(SnmpAdminString):
    """Custom type cLWlanIosQosUpStreamProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanIosQosUpStreamProfileName_Type.__name__ = "SnmpAdminString"
_CLWlanIosQosUpStreamProfileName_Object = MibTableColumn
cLWlanIosQosUpStreamProfileName = _CLWlanIosQosUpStreamProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 4, 1, 5),
    _CLWlanIosQosUpStreamProfileName_Type()
)
cLWlanIosQosUpStreamProfileName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanIosQosUpStreamProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanIosQosUpStreamProfileName.setDescription("This object represents the profile name used for upstream QOS configuration on this WLAN.")


class _CLWlanIosQosDownStreamProfileName_Type(SnmpAdminString):
    """Custom type cLWlanIosQosDownStreamProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanIosQosDownStreamProfileName_Type.__name__ = "SnmpAdminString"
_CLWlanIosQosDownStreamProfileName_Object = MibTableColumn
cLWlanIosQosDownStreamProfileName = _CLWlanIosQosDownStreamProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 4, 1, 6),
    _CLWlanIosQosDownStreamProfileName_Type()
)
cLWlanIosQosDownStreamProfileName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanIosQosDownStreamProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanIosQosDownStreamProfileName.setDescription("This object represents the profile name used for downstream QOS configuration on this WLAN.")
_CLWlanIngressDHCPOption82Format_Type = Unsigned32
_CLWlanIngressDHCPOption82Format_Object = MibTableColumn
cLWlanIngressDHCPOption82Format = _CLWlanIngressDHCPOption82Format_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 4, 1, 7),
    _CLWlanIngressDHCPOption82Format_Type()
)
cLWlanIngressDHCPOption82Format.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanIngressDHCPOption82Format.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanIngressDHCPOption82Format.setDescription("This object represents the DHCP Option82 format for this WLAN.")
_CLWlanIngressDHCPOption82Ascii_Type = TruthValue
_CLWlanIngressDHCPOption82Ascii_Object = MibTableColumn
cLWlanIngressDHCPOption82Ascii = _CLWlanIngressDHCPOption82Ascii_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 4, 1, 8),
    _CLWlanIngressDHCPOption82Ascii_Type()
)
cLWlanIngressDHCPOption82Ascii.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanIngressDHCPOption82Ascii.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanIngressDHCPOption82Ascii.setDescription("This object represents the DHCP Option82 Ascii option for this WLAN.")
_CLWlanIngressDHCPOption82Rid_Type = TruthValue
_CLWlanIngressDHCPOption82Rid_Object = MibTableColumn
cLWlanIngressDHCPOption82Rid = _CLWlanIngressDHCPOption82Rid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 4, 1, 9),
    _CLWlanIngressDHCPOption82Rid_Type()
)
cLWlanIngressDHCPOption82Rid.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanIngressDHCPOption82Rid.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanIngressDHCPOption82Rid.setDescription("This object represents the DHCP Option82 Rid option for this WLAN.")
_CLWlanIngressDHCPOption82Enable_Type = TruthValue
_CLWlanIngressDHCPOption82Enable_Object = MibTableColumn
cLWlanIngressDHCPOption82Enable = _CLWlanIngressDHCPOption82Enable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 4, 1, 10),
    _CLWlanIngressDHCPOption82Enable_Type()
)
cLWlanIngressDHCPOption82Enable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanIngressDHCPOption82Enable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanIngressDHCPOption82Enable.setDescription("This object represents the DHCP Option82 state for this WLAN.")
_CLWlanIosScanDeferPriority_Type = Unsigned32
_CLWlanIosScanDeferPriority_Object = MibTableColumn
cLWlanIosScanDeferPriority = _CLWlanIosScanDeferPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 4, 1, 11),
    _CLWlanIosScanDeferPriority_Type()
)
cLWlanIosScanDeferPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanIosScanDeferPriority.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanIosScanDeferPriority.setDescription("This object specifies the priority of packets that defer the off-channel scan. This is used in off-channel scanning to improve performance for medical devices using Radio Resource Management. Each bit represents a packet type for which off-channel scanning needs to be deferred.")
_CLWlanIosWebAuthParameterMapName_Type = SnmpAdminString
_CLWlanIosWebAuthParameterMapName_Object = MibTableColumn
cLWlanIosWebAuthParameterMapName = _CLWlanIosWebAuthParameterMapName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 4, 1, 12),
    _CLWlanIosWebAuthParameterMapName_Type()
)
cLWlanIosWebAuthParameterMapName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanIosWebAuthParameterMapName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanIosWebAuthParameterMapName.setDescription("This object represents the web auth parameter name on this WLAN.")


class _CLWlanIosQosClientUpStreamProfileName_Type(SnmpAdminString):
    """Custom type cLWlanIosQosClientUpStreamProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanIosQosClientUpStreamProfileName_Type.__name__ = "SnmpAdminString"
_CLWlanIosQosClientUpStreamProfileName_Object = MibTableColumn
cLWlanIosQosClientUpStreamProfileName = _CLWlanIosQosClientUpStreamProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 4, 1, 13),
    _CLWlanIosQosClientUpStreamProfileName_Type()
)
cLWlanIosQosClientUpStreamProfileName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanIosQosClientUpStreamProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanIosQosClientUpStreamProfileName.setDescription("This object represents the profile name used for upstream QOS client configuration on this WLAN.")


class _CLWlanIosQosClientDownStreamProfileName_Type(SnmpAdminString):
    """Custom type cLWlanIosQosClientDownStreamProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanIosQosClientDownStreamProfileName_Type.__name__ = "SnmpAdminString"
_CLWlanIosQosClientDownStreamProfileName_Object = MibTableColumn
cLWlanIosQosClientDownStreamProfileName = _CLWlanIosQosClientDownStreamProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 4, 1, 14),
    _CLWlanIosQosClientDownStreamProfileName_Type()
)
cLWlanIosQosClientDownStreamProfileName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanIosQosClientDownStreamProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanIosQosClientDownStreamProfileName.setDescription("This object represents the profile name used for downstream QOS client configuration on this WLAN.")


class _CLWlanIosAuthorizationMethodListName_Type(SnmpAdminString):
    """Custom type cLWlanIosAuthorizationMethodListName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanIosAuthorizationMethodListName_Type.__name__ = "SnmpAdminString"
_CLWlanIosAuthorizationMethodListName_Object = MibTableColumn
cLWlanIosAuthorizationMethodListName = _CLWlanIosAuthorizationMethodListName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 4, 1, 15),
    _CLWlanIosAuthorizationMethodListName_Type()
)
cLWlanIosAuthorizationMethodListName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanIosAuthorizationMethodListName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanIosAuthorizationMethodListName.setDescription("This object represents the method list name used for 802.1x authorization on this WLAN. This could be LDAP, RADIUS, LOCAL AUTH.")


class _CLWlanIosWebAuthAuthorizationMethodListName_Type(SnmpAdminString):
    """Custom type cLWlanIosWebAuthAuthorizationMethodListName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanIosWebAuthAuthorizationMethodListName_Type.__name__ = "SnmpAdminString"
_CLWlanIosWebAuthAuthorizationMethodListName_Object = MibTableColumn
cLWlanIosWebAuthAuthorizationMethodListName = _CLWlanIosWebAuthAuthorizationMethodListName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 4, 1, 16),
    _CLWlanIosWebAuthAuthorizationMethodListName_Type()
)
cLWlanIosWebAuthAuthorizationMethodListName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanIosWebAuthAuthorizationMethodListName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanIosWebAuthAuthorizationMethodListName.setDescription("This object represents the method list name used for webauth authorization on this WLAN. This could be LDAP, RADIUS, LOCAL AUTH.")


class _CLWlanIosMacOverrideMethodListName_Type(SnmpAdminString):
    """Custom type cLWlanIosMacOverrideMethodListName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLWlanIosMacOverrideMethodListName_Type.__name__ = "SnmpAdminString"
_CLWlanIosMacOverrideMethodListName_Object = MibTableColumn
cLWlanIosMacOverrideMethodListName = _CLWlanIosMacOverrideMethodListName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 4, 1, 17),
    _CLWlanIosMacOverrideMethodListName_Type()
)
cLWlanIosMacOverrideMethodListName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanIosMacOverrideMethodListName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanIosMacOverrideMethodListName.setDescription("This object represents the method list name used for mab authorization on this WLAN. This could be LDAP, RADIUS, LOCAL AUTH.")
_CLWlanFlexibleNetflowTable_Object = MibTable
cLWlanFlexibleNetflowTable = _CLWlanFlexibleNetflowTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 5)
)
if mibBuilder.loadTexts:
    cLWlanFlexibleNetflowTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanFlexibleNetflowTable.setDescription("This table represents the flexible netflow policy details per WLAN for AVC. The creation of a new row in cLWlanFlexibleConfigTable, through an explicit network management action, results in creation of an entry in this table. Similarly, deletion of a row in cLWlanConfigTable through user action causes the deletion of corresponding rows in this table. For each wlan, there will be zero to many instances of flexible netflow policies.")
_CLWlanFlexibleNetflowEntry_Object = MibTableRow
cLWlanFlexibleNetflowEntry = _CLWlanFlexibleNetflowEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 5, 1)
)
cLWlanFlexibleNetflowEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanIndex"),
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanFlexibleNetflowPolicyTypeIndex"),
)
if mibBuilder.loadTexts:
    cLWlanFlexibleNetflowEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanFlexibleNetflowEntry.setDescription("Each entry represents a conceptual row in this table and provides the information about the flexible netflow policy types associated on the WLAN, uniquely identified by the cLWlanIndex and cLWlanFlexibleNetflowPolicyTypeIndex.")


class _CLWlanFlexibleNetflowPolicyTypeIndex_Type(Integer32):
    """Custom type cLWlanFlexibleNetflowPolicyTypeIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("none", 0),
          ("ipv4InputPolicy", 1),
          ("ipv4OutputPolicy", 2),
          ("ipv6InputPolicy", 3),
          ("ipv6OutputPolicy", 4),
          ("datalinkInputPolicy", 5),
          ("datalinkOutputPolicy", 6))
    )


_CLWlanFlexibleNetflowPolicyTypeIndex_Type.__name__ = "Integer32"
_CLWlanFlexibleNetflowPolicyTypeIndex_Object = MibTableColumn
cLWlanFlexibleNetflowPolicyTypeIndex = _CLWlanFlexibleNetflowPolicyTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 5, 1, 1),
    _CLWlanFlexibleNetflowPolicyTypeIndex_Type()
)
cLWlanFlexibleNetflowPolicyTypeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLWlanFlexibleNetflowPolicyTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanFlexibleNetflowPolicyTypeIndex.setDescription("This object is used to set the netflow traffic direction for AVC. none(0) capture no traffic IPV4 Input Policy(1) - IPV4 input policy IPV4OutputPolicy(2) - IPV4 output policy IPV6InputPolicy(3) - IPV6 input policy IPV6OutputPolicy(4) - IPV6 output policy DatalinkInputPolicy(5) - Datalink input policy DatalinkOutputPolicy(6) - Datalink output policy.")
_CLWlanFlexibleNetflowMonitorName_Type = SnmpAdminString
_CLWlanFlexibleNetflowMonitorName_Object = MibTableColumn
cLWlanFlexibleNetflowMonitorName = _CLWlanFlexibleNetflowMonitorName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 5, 1, 2),
    _CLWlanFlexibleNetflowMonitorName_Type()
)
cLWlanFlexibleNetflowMonitorName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanFlexibleNetflowMonitorName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanFlexibleNetflowMonitorName.setDescription("This object represents the flexible netflow monitor name assigned to this WLAN.")
_CLWlanFlexibleNetflowRowStatus_Type = RowStatus
_CLWlanFlexibleNetflowRowStatus_Object = MibTableColumn
cLWlanFlexibleNetflowRowStatus = _CLWlanFlexibleNetflowRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 5, 1, 3),
    _CLWlanFlexibleNetflowRowStatus_Type()
)
cLWlanFlexibleNetflowRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanFlexibleNetflowRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanFlexibleNetflowRowStatus.setDescription("Row Status for creation/deletion of a particular flexible netflow policy entry from the table")
_CLWlan11axConfigTable_Object = MibTable
cLWlan11axConfigTable = _CLWlan11axConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 9)
)
if mibBuilder.loadTexts:
    cLWlan11axConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11axConfigTable.setDescription("This table represents the WLAN configuration for the 802.11ax APs that have joined this controller. The creation of a new row in cLWlanConfigTable, through an explicit network management action, results in creation of an entry in this table. Similarly, deletion of a row in cLWlanConfigTable through user action causes the deletion of corresponding row in this table. This table has an one-to-one relationship with cLWlanConfigTable. There exists an entry in this table for each corresponding entry in the cLWlanConfigTable.")
_CLWlan11axConfigEntry_Object = MibTableRow
cLWlan11axConfigEntry = _CLWlan11axConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 9, 1)
)
cLWlan11axConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanIndex"),
)
if mibBuilder.loadTexts:
    cLWlan11axConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11axConfigEntry.setDescription("Each entry represents a conceptual row in this table and provides the information about the clients associated on the WLAN, uniquely identified by the cLWlanIndex.")


class _CLWlan11axMuMimoUplinkEnable_Type(TruthValue):
    """Custom type cLWlan11axMuMimoUplinkEnable based on TruthValue"""
    defaultValue = 2


_CLWlan11axMuMimoUplinkEnable_Type.__name__ = "TruthValue"
_CLWlan11axMuMimoUplinkEnable_Object = MibTableColumn
cLWlan11axMuMimoUplinkEnable = _CLWlan11axMuMimoUplinkEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 9, 1, 1),
    _CLWlan11axMuMimoUplinkEnable_Type()
)
cLWlan11axMuMimoUplinkEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlan11axMuMimoUplinkEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11axMuMimoUplinkEnable.setDescription("This object specifies whether 11ax Multi User Multiple Input Multiple output Uplink is enabled or disabled for the WLAN. MIMO is an antenna technology for wireless communications in which multiple antennas are used at both the source (transmitter) and the destination (receiver).The 802.11ax Multi-user MIMO allow more users to claim MIMO simultaneously. A value of 'true' indicates that 11ax MU MIMO uplink is enabled on WLAN. A value of 'false' indicates that 11ax MU MIMO uplink is disabled on the WLAN.")


class _CLWlan11axMuMimoDownlinkEnable_Type(TruthValue):
    """Custom type cLWlan11axMuMimoDownlinkEnable based on TruthValue"""
    defaultValue = 2


_CLWlan11axMuMimoDownlinkEnable_Type.__name__ = "TruthValue"
_CLWlan11axMuMimoDownlinkEnable_Object = MibTableColumn
cLWlan11axMuMimoDownlinkEnable = _CLWlan11axMuMimoDownlinkEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 9, 1, 2),
    _CLWlan11axMuMimoDownlinkEnable_Type()
)
cLWlan11axMuMimoDownlinkEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlan11axMuMimoDownlinkEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11axMuMimoDownlinkEnable.setDescription("This object specifies whether 11ax Multi User Multiple Input Multiple Output Downlink is enabled or disabled for the WLAN. MIMO is an antenna technology for wireless communications in which multiple antennas are used at both the source (transmitter) and the destination (receiver).The 802.11ax Multi-user MIMO allow more users to claim MIMO simultaneously. A value of 'true' indicates that 11ax MU MIMO Downlink is enabled on the WLAN. A value of 'false' indicates that 11ax MU MIMO Downlink is disabled on the WLAN")


class _CLWlan11axOfdmaUplinkEnable_Type(TruthValue):
    """Custom type cLWlan11axOfdmaUplinkEnable based on TruthValue"""
    defaultValue = 2


_CLWlan11axOfdmaUplinkEnable_Type.__name__ = "TruthValue"
_CLWlan11axOfdmaUplinkEnable_Object = MibTableColumn
cLWlan11axOfdmaUplinkEnable = _CLWlan11axOfdmaUplinkEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 9, 1, 3),
    _CLWlan11axOfdmaUplinkEnable_Type()
)
cLWlan11axOfdmaUplinkEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlan11axOfdmaUplinkEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11axOfdmaUplinkEnable.setDescription("This object specifies whether 11ax Orthogonal Frequency Division Multiple Access uplink is enabled or disabled for the WLAN.OFDMA allows multiple users to transmit simultaneously and share the available bandwidth of a channel where each user is allotted a portion of the available spectrum.This allows the access point to satisfy the data rate requirements of each individual user. A value of 'true' indicates that 11ax OFDMA Uplink is enabled on the WLAN. A value of 'false' indicates that 11ax OFDMA Uplink is disabled on the WLAN.")


class _CLWlan11axOfdmaDownlinkEnable_Type(TruthValue):
    """Custom type cLWlan11axOfdmaDownlinkEnable based on TruthValue"""
    defaultValue = 2


_CLWlan11axOfdmaDownlinkEnable_Type.__name__ = "TruthValue"
_CLWlan11axOfdmaDownlinkEnable_Object = MibTableColumn
cLWlan11axOfdmaDownlinkEnable = _CLWlan11axOfdmaDownlinkEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 9, 1, 4),
    _CLWlan11axOfdmaDownlinkEnable_Type()
)
cLWlan11axOfdmaDownlinkEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlan11axOfdmaDownlinkEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11axOfdmaDownlinkEnable.setDescription("This object specifies whether 11ax Orthogonal Frequency Division Multiple Access downlink is enabled or disabled for the WLAN. OFDMA allows multiple users to transmit simultaneously and share the available bandwidth of a channel where each user is allotted a portion of the available spectrum.This allows the access point to satisfy the data rate requirements of each individual user. A value of 'true' indicates that 11ax OFDMA Downlink is enabled on the WLAN. A value of 'false' indicates that 11ax OFDMA Downlink is disabled on the WLAN.")


class _CLWlan11axTargetWaketimeEnable_Type(TruthValue):
    """Custom type cLWlan11axTargetWaketimeEnable based on TruthValue"""
    defaultValue = 2


_CLWlan11axTargetWaketimeEnable_Type.__name__ = "TruthValue"
_CLWlan11axTargetWaketimeEnable_Object = MibTableColumn
cLWlan11axTargetWaketimeEnable = _CLWlan11axTargetWaketimeEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 9, 1, 5),
    _CLWlan11axTargetWaketimeEnable_Type()
)
cLWlan11axTargetWaketimeEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlan11axTargetWaketimeEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11axTargetWaketimeEnable.setDescription("This object specifies whether 11ax TargetWaketime is enabled or disabled for the WLAN. Target Wake Time (TWT) is a function that permits an AP to define a specific time or set of times for individual stations (associated to this wlan) to access the medium. A value of 'true' indicates that 11ax TargetWaketime is enabled on the WLAN. A value of 'false' indicates that 11ax TargetWaketime is disabled on the WLAN.")


class _CLWlan11axBssColorModeEnable_Type(TruthValue):
    """Custom type cLWlan11axBssColorModeEnable based on TruthValue"""
    defaultValue = 2


_CLWlan11axBssColorModeEnable_Type.__name__ = "TruthValue"
_CLWlan11axBssColorModeEnable_Object = MibTableColumn
cLWlan11axBssColorModeEnable = _CLWlan11axBssColorModeEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 9, 1, 6),
    _CLWlan11axBssColorModeEnable_Type()
)
cLWlan11axBssColorModeEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlan11axBssColorModeEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11axBssColorModeEnable.setDescription("This object specifies whether 11ax Basic service set color mode is enabled or disabled for the WLAN. BSS Coloring is a method of reducing medium contention overhead due to overlapping basic service set (OBSS) and spatial reuse. 802.11ax pre-amble assigns a BSS color value(0-255)to each AP so that stations can differentiate between BSSs and new channel access behavior will be assigned based on the color detected. Thereby decreasing interference. A value of 'true' indicates that 11ax Bss color mode is enabled on the WLAN. A value of 'false' indicates tha 11ax Bss color mode is disabled on the WLAN.")


class _CLWlan11axBssColorCode_Type(Unsigned32):
    """Custom type cLWlan11axBssColorCode based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CLWlan11axBssColorCode_Type.__name__ = "Unsigned32"
_CLWlan11axBssColorCode_Object = MibTableColumn
cLWlan11axBssColorCode = _CLWlan11axBssColorCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 9, 1, 7),
    _CLWlan11axBssColorCode_Type()
)
cLWlan11axBssColorCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlan11axBssColorCode.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11axBssColorCode.setDescription("This object specifies 11ax Basic service set color code value (0-255) of the WLAN. BSS Coloring is a method of reducing medium contention overhead due to overlapping basic service set (OBSS) and spatial reuse. 802.11ax pre-amble assigns a BSS color value(0-255)to each AP so that stations can differentiate between BSSs and new channel access behavior will be assigned based on the color detected. Thereby decreasing interference.")


class _CLWlan11axBssPartialColorEnable_Type(TruthValue):
    """Custom type cLWlan11axBssPartialColorEnable based on TruthValue"""
    defaultValue = 2


_CLWlan11axBssPartialColorEnable_Type.__name__ = "TruthValue"
_CLWlan11axBssPartialColorEnable_Object = MibTableColumn
cLWlan11axBssPartialColorEnable = _CLWlan11axBssPartialColorEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 9, 1, 8),
    _CLWlan11axBssPartialColorEnable_Type()
)
cLWlan11axBssPartialColorEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlan11axBssPartialColorEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11axBssPartialColorEnable.setDescription("This object specifies whether 11ax Basic service set Partial color mode is enabled or disabled for the WLAN. BSS Partial Colorig is method of BSS coloring in which a receiving station identifies the BSS from the AP so that the station can use the channel access rules or reduce power consumption. A value of 'true' indicates 11ax Bss Partial color mode is enabled on the WLAN. A value of 'false' indicates 11ax Bss Partial color mode is disabled on the WLAN.")


class _CLWlan11axTwtBroadcastSupport_Type(TruthValue):
    """Custom type cLWlan11axTwtBroadcastSupport based on TruthValue"""
    defaultValue = 1


_CLWlan11axTwtBroadcastSupport_Type.__name__ = "TruthValue"
_CLWlan11axTwtBroadcastSupport_Object = MibTableColumn
cLWlan11axTwtBroadcastSupport = _CLWlan11axTwtBroadcastSupport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 1, 9, 1, 9),
    _CLWlan11axTwtBroadcastSupport_Type()
)
cLWlan11axTwtBroadcastSupport.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlan11axTwtBroadcastSupport.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11axTwtBroadcastSupport.setDescription("This object specifies whether 11ax TargetWaketime broadcast support is enabled or disabled for the WLAN. Target Wake Time (TWT) broadcast support is a function that permits an AP to support broadcast method on a wlan for an individual station (associated to this wlan) to access the medium. A value of 'true' indicates that 11ax TargetWaketime broadcast support is enabled on the WLAN. A value of 'false' indicates that 11ax TargetWaketime broadcast support is disabled on the WLAN.")
_CiscoLwappAPGroupsVlanConfig_ObjectIdentity = ObjectIdentity
ciscoLwappAPGroupsVlanConfig = _CiscoLwappAPGroupsVlanConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2)
)
_CLAPGroupsVlanConfigTable_Object = MibTable
cLAPGroupsVlanConfigTable = _CLAPGroupsVlanConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cLAPGroupsVlanConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsVlanConfigTable.setDescription("A table for the WLAN-interface-mappings and WLAN-NAC settings allowed for each configured site. Each site can have a set of WLANs associated with it. Rows are added or deleted by explicit management actions initiated by the user from a network management station through the cLAPGroupsVlanConfigRowStatus object.")
_CLAPGroupsVlanConfigEntry_Object = MibTableRow
cLAPGroupsVlanConfigEntry = _CLAPGroupsVlanConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 1, 1)
)
cLAPGroupsVlanConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLAPGroupName"),
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanProfileName"),
)
if mibBuilder.loadTexts:
    cLAPGroupsVlanConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsVlanConfigEntry.setDescription("An entry in cLAPGroupsVlanMappingTable. cLWlanProfileName is mandatory for creating a entry in cLWlanConfigEntry.")


class _CLAPGroupName_Type(OctetString):
    """Custom type cLAPGroupName based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CLAPGroupName_Type.__name__ = "OctetString"
_CLAPGroupName_Object = MibTableColumn
cLAPGroupName = _CLAPGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 1, 1, 1),
    _CLAPGroupName_Type()
)
cLAPGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLAPGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupName.setDescription("This object uniquely identifies a AP group. The string is an unique name assigned to a site.")


class _CLAPGroupsVlanMappingInterfaceName_Type(OctetString):
    """Custom type cLAPGroupsVlanMappingInterfaceName based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLAPGroupsVlanMappingInterfaceName_Type.__name__ = "OctetString"
_CLAPGroupsVlanMappingInterfaceName_Object = MibTableColumn
cLAPGroupsVlanMappingInterfaceName = _CLAPGroupsVlanMappingInterfaceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 1, 1, 2),
    _CLAPGroupsVlanMappingInterfaceName_Type()
)
cLAPGroupsVlanMappingInterfaceName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupsVlanMappingInterfaceName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cLAPGroupsVlanMappingInterfaceName.setDescription("This object represents the interface to be used when a client connects to the 'cLWlanProfileName' WLAN on the AP. When an AP is associated with a site, and the site has an associated set of WLANs, then only those WLANs are beamed by the AP. cLAPGroupsVlanMappingInterfaceName object is superseded by cLAPGroupsVlanMappingInterfaceNameRev1.")


class _CLAPGroupNACSupport_Type(TruthValue):
    """Custom type cLAPGroupNACSupport based on TruthValue"""
    defaultValue = 2


_CLAPGroupNACSupport_Type.__name__ = "TruthValue"
_CLAPGroupNACSupport_Object = MibTableColumn
cLAPGroupNACSupport = _CLAPGroupNACSupport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 1, 1, 3),
    _CLAPGroupNACSupport_Type()
)
cLAPGroupNACSupport.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupNACSupport.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNACSupport.setDescription("This object is used to configure the NAC- Out Of Band(OOB) support for this AP groups VLAN. A value of 'true' indicates that the AP group supports the NAC- Out Of Band(OOB) feature. A value of 'false' indicates that the AP group does not support the NAC- Out Of Band(OOB) feature.")
_CLAPGroupsVlanConfigRowStatus_Type = RowStatus
_CLAPGroupsVlanConfigRowStatus_Object = MibTableColumn
cLAPGroupsVlanConfigRowStatus = _CLAPGroupsVlanConfigRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 1, 1, 4),
    _CLAPGroupsVlanConfigRowStatus_Type()
)
cLAPGroupsVlanConfigRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupsVlanConfigRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsVlanConfigRowStatus.setDescription("This is the status column for this row and used to create and delete specific instances of rows in this table.")


class _CLAPGroupsVlanConfigStorageType_Type(StorageType):
    """Custom type cLAPGroupsVlanConfigStorageType based on StorageType"""
    defaultValue = 3


_CLAPGroupsVlanConfigStorageType_Type.__name__ = "StorageType"
_CLAPGroupsVlanConfigStorageType_Object = MibTableColumn
cLAPGroupsVlanConfigStorageType = _CLAPGroupsVlanConfigStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 1, 1, 5),
    _CLAPGroupsVlanConfigStorageType_Type()
)
cLAPGroupsVlanConfigStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupsVlanConfigStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsVlanConfigStorageType.setDescription("This object represnts the storage type for this conceptual row.")
_CLAPGroupsWlanOrderIndex_Type = Unsigned32
_CLAPGroupsWlanOrderIndex_Object = MibTableColumn
cLAPGroupsWlanOrderIndex = _CLAPGroupsWlanOrderIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 1, 1, 6),
    _CLAPGroupsWlanOrderIndex_Type()
)
cLAPGroupsWlanOrderIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLAPGroupsWlanOrderIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsWlanOrderIndex.setDescription("This object represnts the position of a wlan in each AP group. When a WLAN is added to an AP group, it will be placed in the lowest available slot in an array of size 16. This index will determine the order in which the WLAN is applied on an AP in that group.")


class _CLAPGroupsVlanMappingInterfaceNameRev1_Type(OctetString):
    """Custom type cLAPGroupsVlanMappingInterfaceNameRev1 based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 128),
    )


_CLAPGroupsVlanMappingInterfaceNameRev1_Type.__name__ = "OctetString"
_CLAPGroupsVlanMappingInterfaceNameRev1_Object = MibTableColumn
cLAPGroupsVlanMappingInterfaceNameRev1 = _CLAPGroupsVlanMappingInterfaceNameRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 1, 1, 7),
    _CLAPGroupsVlanMappingInterfaceNameRev1_Type()
)
cLAPGroupsVlanMappingInterfaceNameRev1.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupsVlanMappingInterfaceNameRev1.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsVlanMappingInterfaceNameRev1.setDescription("This object represents the interface to be used when a client connects to the 'cLWlanProfileName' WLAN on the AP. When an AP is associated with a site, and the site has an associated set of WLANs, then only those WLANs are beamed by the AP.")
_CLAPGroupsVenueConfigTable_Object = MibTable
cLAPGroupsVenueConfigTable = _CLAPGroupsVenueConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cLAPGroupsVenueConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsVenueConfigTable.setDescription("A table for the configuring Venue details for a configured site.")
_CLAPGroupsVenueConfigEntry_Object = MibTableRow
cLAPGroupsVenueConfigEntry = _CLAPGroupsVenueConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 2, 1)
)
cLAPGroupsVenueConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLAPGroupName"),
)
if mibBuilder.loadTexts:
    cLAPGroupsVenueConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsVenueConfigEntry.setDescription("An entry in cLAPGroupsVlanMappingTable. cLWlanProfileName is mandatory for creating a entry in cLWlanConfigEntry.")


class _CLAPGroupsVenueConfigVenueGroup_Type(Integer32):
    """Custom type cLAPGroupsVenueConfigVenueGroup based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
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
        *(("unspecified", 1),
          ("assembly", 2),
          ("business", 3),
          ("educational", 4),
          ("factoryAndIndustrial", 5),
          ("institutional", 6),
          ("mercantile", 7),
          ("residential", 8),
          ("storage", 9),
          ("utilityAndMisc", 10),
          ("vehicular", 11),
          ("outdoor", 12))
    )


_CLAPGroupsVenueConfigVenueGroup_Type.__name__ = "Integer32"
_CLAPGroupsVenueConfigVenueGroup_Object = MibTableColumn
cLAPGroupsVenueConfigVenueGroup = _CLAPGroupsVenueConfigVenueGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 2, 1, 1),
    _CLAPGroupsVenueConfigVenueGroup_Type()
)
cLAPGroupsVenueConfigVenueGroup.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLAPGroupsVenueConfigVenueGroup.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsVenueConfigVenueGroup.setDescription("This object indicates the venue group for this AP Group.")


class _CLAPGroupsVenueConfigVenueType_Type(Integer32):
    """Custom type cLAPGroupsVenueConfigVenueType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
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
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              22,
              23,
              24,
              25,
              26,
              27,
              28,
              29,
              30,
              31,
              32,
              33,
              34,
              35,
              36,
              37,
              38,
              39,
              40,
              41,
              42,
              43,
              44,
              45,
              46,
              47,
              48,
              49,
              50,
              51,
              52,
              53,
              54,
              55,
              56,
              57,
              58,
              59,
              60,
              61,
              62,
              63,
              64,
              65,
              66)
        )
    )
    namedValues = NamedValues(
        *(("unspecified", 1),
          ("unspecifiedAssembly", 2),
          ("arena", 3),
          ("stadium", 4),
          ("passengerTerminal", 5),
          ("amphitheater", 6),
          ("amusementPark", 7),
          ("placeOfWorship", 8),
          ("conventionCenter", 9),
          ("library", 10),
          ("museum", 11),
          ("restaurant", 12),
          ("theater", 13),
          ("bar", 14),
          ("coffeeShop", 15),
          ("zooOrAquarium", 16),
          ("emergencyCoordinationCenter", 17),
          ("unspecifiedBusiness", 18),
          ("doctorOrDentistOffice", 19),
          ("bank", 20),
          ("fireStation", 21),
          ("policeStation", 22),
          ("postOffice", 23),
          ("professionalOffice", 24),
          ("researchAndDevelopmentFacility", 25),
          ("attorneyOffice", 26),
          ("unspecifiedEducational", 27),
          ("schoolPrimary", 28),
          ("schoolSecondary", 29),
          ("universityOrCollege", 30),
          ("unspecifiedFactoryAndIndustrial", 31),
          ("factory", 32),
          ("unspecifiedInstitutional", 33),
          ("hospital", 34),
          ("longTermCareFacility", 35),
          ("alcoholAndDrugRehabilitationCenter", 36),
          ("groupHome", 37),
          ("prisonOrJail", 38),
          ("unspecifiedMercantile", 39),
          ("retailStore", 40),
          ("groceryMarket", 41),
          ("atomotiveServiceStation", 42),
          ("shoppingMall", 43),
          ("gasStation", 44),
          ("unspecifiedResidential", 45),
          ("privateResidence", 46),
          ("hotelOrMotel", 47),
          ("dormitory", 48),
          ("boardingHouse", 49),
          ("unspecifiedStorage", 50),
          ("unspecifiedUtility", 51),
          ("unspecifiedVehicular", 52),
          ("automobileOrTruck", 53),
          ("airplane", 54),
          ("bus", 55),
          ("ferry", 56),
          ("shipOrBoat", 57),
          ("train", 58),
          ("motorBike", 59),
          ("unspecifiedOutdoor", 60),
          ("muniMeshNetwork", 61),
          ("cityPark", 62),
          ("restArea", 63),
          ("trafficControl", 64),
          ("busStop", 65),
          ("kiosk", 66))
    )


_CLAPGroupsVenueConfigVenueType_Type.__name__ = "Integer32"
_CLAPGroupsVenueConfigVenueType_Object = MibTableColumn
cLAPGroupsVenueConfigVenueType = _CLAPGroupsVenueConfigVenueType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 2, 1, 2),
    _CLAPGroupsVenueConfigVenueType_Type()
)
cLAPGroupsVenueConfigVenueType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLAPGroupsVenueConfigVenueType.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsVenueConfigVenueType.setDescription("This object indicates the venue type within a particular venue group,for this AP Group. The Venue group-Venue Type relationship is per the following table: Venue Group Venue Type Code Venue Description =========== =============== ================= 0 0 Unspecified 0 1-255 Reserved 1 0 Unspecified Assembly 1 1 Arena 1 2 Stadium 1 3 Passenger Terminal (e.g., airport, port, bus station, ferry terminal, train station) 1 4 Amphitheater 1 5 Amusement Park 1 6 Place of Worship 1 7 Convention Center 1 8 Library 1 9 Museum 1 10 Restaurant 1 11 Theater 1 12 Bar 1 13 Coffee Shop 1 14 Zoo or Aquarium 1 15 Emergency Coordination Center 1 16-255 Reserved 2 0 Unspecified Business 2 1 Doctor or Dentist office 2 2 Bank 2 3 Fire Station 2 4 Police Station 2 6 Post Office 2 7 Professional Office 2 8 Research and Development Facility 2 9 Attorney Office 2 10-255 Reserved 3 0 Unspecified Educational 3 1 School, Primary 3 2 School, Secondary 3 3 University or College 3 4-255 Reserved 4 0 Unspecified Factory and Industrial Factory 4 2-255 Reserved 5 0 Unspecified Institutional 5 1 Hospital 5 2 Long-Term Care Facility (e.g., Nursing home, Hospice, etc.) 5 3 Alcohol and Drug Re-habilitation Center 5 4 Group Home 5 5 Prison or Jail 5 6-255 Reserved 6 0 Unspecified Mercantile 6 1 Retail Store 6 2 Grocery Market 6 3 Automotive Service Station 6 4-255 Reserved 7 0 Unspecified Residential 7 1 Hotel or Motel 7 2 Dormitory 7 3 Boarding House 7 4-255 Reserved 8 0-255 Reserved 9 0-255 Reserved 10 0 Unspecified Vehicular 10 1 Automobile or Truck 10 2 Airplane 10 3 Bus 10 4 Ferry 10 5 Ship or Boat 10 6 Train 10 7-255 Reserved 11 0 Unspecified Outdoor 11 1 Muni-mesh Network 11 2 City Park 11 3-255 Reserved")


class _CLAPGroupsVenueConfigVenueName_Type(SnmpAdminString):
    """Custom type cLAPGroupsVenueConfigVenueName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 252),
    )


_CLAPGroupsVenueConfigVenueName_Type.__name__ = "SnmpAdminString"
_CLAPGroupsVenueConfigVenueName_Object = MibTableColumn
cLAPGroupsVenueConfigVenueName = _CLAPGroupsVenueConfigVenueName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 2, 1, 3),
    _CLAPGroupsVenueConfigVenueName_Type()
)
cLAPGroupsVenueConfigVenueName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLAPGroupsVenueConfigVenueName.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsVenueConfigVenueName.setDescription("This is the venue name defined for this AP Group.")


class _CLAPGroupsVenueConfigLanguage_Type(SnmpAdminString):
    """Custom type cLAPGroupsVenueConfigLanguage based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 3),
    )


_CLAPGroupsVenueConfigLanguage_Type.__name__ = "SnmpAdminString"
_CLAPGroupsVenueConfigLanguage_Object = MibTableColumn
cLAPGroupsVenueConfigLanguage = _CLAPGroupsVenueConfigLanguage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 2, 1, 4),
    _CLAPGroupsVenueConfigLanguage_Type()
)
cLAPGroupsVenueConfigLanguage.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLAPGroupsVenueConfigLanguage.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsVenueConfigLanguage.setDescription("This is the Language defined for this AP Group.")


class _CLAPGroupsOperatingClass_Type(Bits):
    """Custom type cLAPGroupsOperatingClass based on Bits"""
    namedValues = NamedValues(
        *(("class81", 0),
          ("class83", 1),
          ("class84", 2),
          ("class112", 3),
          ("class113", 4),
          ("class115", 5),
          ("class116", 6),
          ("class117", 7),
          ("class118", 8),
          ("class119", 9),
          ("class120", 10),
          ("class121", 11),
          ("class122", 12),
          ("class123", 13),
          ("class124", 14),
          ("class125", 15),
          ("class126", 16),
          ("class127", 17))
    )

_CLAPGroupsOperatingClass_Type.__name__ = "Bits"
_CLAPGroupsOperatingClass_Object = MibTableColumn
cLAPGroupsOperatingClass = _CLAPGroupsOperatingClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 2, 1, 5),
    _CLAPGroupsOperatingClass_Type()
)
cLAPGroupsOperatingClass.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLAPGroupsOperatingClass.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsOperatingClass.setDescription("This object specifies the the group of channels on the frequency band(s) the access network operates.")
_CLAPGroupsMultipleVenueTable_Object = MibTable
cLAPGroupsMultipleVenueTable = _CLAPGroupsMultipleVenueTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cLAPGroupsMultipleVenueTable.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsMultipleVenueTable.setDescription("Table for configuring multiple venues for a configured site.")
_CLAPGroupsMultipleVenueEntry_Object = MibTableRow
cLAPGroupsMultipleVenueEntry = _CLAPGroupsMultipleVenueEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 3, 1)
)
cLAPGroupsMultipleVenueEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLAPGroupName"),
    (0, "CISCO-LWAPP-WLAN-MIB", "cLAPGroupsMultipleVenueLanguage"),
)
if mibBuilder.loadTexts:
    cLAPGroupsMultipleVenueEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsMultipleVenueEntry.setDescription("An entry in cLAPGroupsMultipleVenueTable. cLAPGroupsMultipleVenueLanguage is mandatory for creating a row in this table.")


class _CLAPGroupsMultipleVenueLanguage_Type(SnmpAdminString):
    """Custom type cLAPGroupsMultipleVenueLanguage based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 3),
    )


_CLAPGroupsMultipleVenueLanguage_Type.__name__ = "SnmpAdminString"
_CLAPGroupsMultipleVenueLanguage_Object = MibTableColumn
cLAPGroupsMultipleVenueLanguage = _CLAPGroupsMultipleVenueLanguage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 3, 1, 1),
    _CLAPGroupsMultipleVenueLanguage_Type()
)
cLAPGroupsMultipleVenueLanguage.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLAPGroupsMultipleVenueLanguage.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsMultipleVenueLanguage.setDescription("This is the Language defined for the particular venue name entry.")


class _CLAPGroupsMultipleVenueName_Type(SnmpAdminString):
    """Custom type cLAPGroupsMultipleVenueName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 252),
    )


_CLAPGroupsMultipleVenueName_Type.__name__ = "SnmpAdminString"
_CLAPGroupsMultipleVenueName_Object = MibTableColumn
cLAPGroupsMultipleVenueName = _CLAPGroupsMultipleVenueName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 3, 1, 2),
    _CLAPGroupsMultipleVenueName_Type()
)
cLAPGroupsMultipleVenueName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupsMultipleVenueName.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsMultipleVenueName.setDescription("This is the one of the venue names defined for this AP Group.")
_CLAPGroupsMultipleVenueRowStatus_Type = RowStatus
_CLAPGroupsMultipleVenueRowStatus_Object = MibTableColumn
cLAPGroupsMultipleVenueRowStatus = _CLAPGroupsMultipleVenueRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 3, 1, 3),
    _CLAPGroupsMultipleVenueRowStatus_Type()
)
cLAPGroupsMultipleVenueRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupsMultipleVenueRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsMultipleVenueRowStatus.setDescription("Row Status for creation/deletion of a particular venue entry in the table.")
_CLAPGroupsPolicyTable_Object = MibTable
cLAPGroupsPolicyTable = _CLAPGroupsPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 4)
)
if mibBuilder.loadTexts:
    cLAPGroupsPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsPolicyTable.setDescription("A table for the policies to be mapped to each AP group on the controller. Rows are added or deleted by explicit management actions initiated by the user from a network management station through the cLAPGroupsPolicyRowStatus object.")
_CLAPGroupsPolicyEntry_Object = MibTableRow
cLAPGroupsPolicyEntry = _CLAPGroupsPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 4, 1)
)
cLAPGroupsPolicyEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLAPGroupName"),
    (0, "CISCO-LWAPP-WLAN-MIB", "cLAPGroupsPolicyWlanId"),
    (0, "CISCO-LWAPP-WLAN-MIB", "cLAPGroupsPolicyPriIndex"),
)
if mibBuilder.loadTexts:
    cLAPGroupsPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsPolicyEntry.setDescription("An entry in cLAPGroupsPolicyTable")
_CLAPGroupsPolicyWlanId_Type = Unsigned32
_CLAPGroupsPolicyWlanId_Object = MibTableColumn
cLAPGroupsPolicyWlanId = _CLAPGroupsPolicyWlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 4, 1, 1),
    _CLAPGroupsPolicyWlanId_Type()
)
cLAPGroupsPolicyWlanId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLAPGroupsPolicyWlanId.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsPolicyWlanId.setDescription("This object specifies the Index of the WLAN on which the Policy will get applied. The WLAN should be present on the AP group.")
_CLAPGroupsPolicyPriIndex_Type = Unsigned32
_CLAPGroupsPolicyPriIndex_Object = MibTableColumn
cLAPGroupsPolicyPriIndex = _CLAPGroupsPolicyPriIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 4, 1, 2),
    _CLAPGroupsPolicyPriIndex_Type()
)
cLAPGroupsPolicyPriIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLAPGroupsPolicyPriIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsPolicyPriIndex.setDescription("This object represents the Priority Index of the policy configured on the AP Group. The Policies will get applied in the order of the priority index.")
_CLAPGroupsPolicyIndex_Type = Unsigned32
_CLAPGroupsPolicyIndex_Object = MibTableColumn
cLAPGroupsPolicyIndex = _CLAPGroupsPolicyIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 4, 1, 3),
    _CLAPGroupsPolicyIndex_Type()
)
cLAPGroupsPolicyIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupsPolicyIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsPolicyIndex.setDescription("This object uniquely specifies a Policy Added to an AP group.")


class _CLAPGroupsPolicyWlanProfile_Type(SnmpAdminString):
    """Custom type cLAPGroupsPolicyWlanProfile based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CLAPGroupsPolicyWlanProfile_Type.__name__ = "SnmpAdminString"
_CLAPGroupsPolicyWlanProfile_Object = MibTableColumn
cLAPGroupsPolicyWlanProfile = _CLAPGroupsPolicyWlanProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 4, 1, 4),
    _CLAPGroupsPolicyWlanProfile_Type()
)
cLAPGroupsPolicyWlanProfile.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLAPGroupsPolicyWlanProfile.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsPolicyWlanProfile.setDescription("This object represents the profile name assigned to this WLAN. This value is assigned during wlan creation using cLWlanProfileName.")
_CLAPGroupsPolicyRowStatus_Type = RowStatus
_CLAPGroupsPolicyRowStatus_Object = MibTableColumn
cLAPGroupsPolicyRowStatus = _CLAPGroupsPolicyRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 4, 1, 5),
    _CLAPGroupsPolicyRowStatus_Type()
)
cLAPGroupsPolicyRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupsPolicyRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsPolicyRowStatus.setDescription("This object specifies the Row Status for creation/deletion of a particular venue entry in the table.")
_CLAPGroupQinqConfigTable_Object = MibTable
cLAPGroupQinqConfigTable = _CLAPGroupQinqConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 5)
)
if mibBuilder.loadTexts:
    cLAPGroupQinqConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupQinqConfigTable.setDescription("A table for the configuring QinQ for an AP group, QinQ is used to append an external VLAN tag for client based on AP Group")
_CLAPGroupQinqConfigEntry_Object = MibTableRow
cLAPGroupQinqConfigEntry = _CLAPGroupQinqConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 5, 1)
)
cLAPGroupQinqConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLAPGroupName"),
)
if mibBuilder.loadTexts:
    cLAPGroupQinqConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupQinqConfigEntry.setDescription("An entry in cLAPGroupQinqConfigTable for the configuring QinQ for an AP group, QinQ is used to append an external VLAN tag for client which connected to the AP that belong to this AP Group")
_CLAPGroupTrafficQinqEnabled_Type = TruthValue
_CLAPGroupTrafficQinqEnabled_Object = MibTableColumn
cLAPGroupTrafficQinqEnabled = _CLAPGroupTrafficQinqEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 5, 1, 1),
    _CLAPGroupTrafficQinqEnabled_Type()
)
cLAPGroupTrafficQinqEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLAPGroupTrafficQinqEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupTrafficQinqEnabled.setDescription("This object specifies the QinQ state for this AP group QinQ is used to append an external VLAN tag for client which connected to the AP that belong to this AP Group - A value of 'true' indicates QinQ is enabled. - A value of 'false' indicates the QinQ is disabled.")
_CLAPGroupDhcpQinqEnabled_Type = TruthValue
_CLAPGroupDhcpQinqEnabled_Object = MibTableColumn
cLAPGroupDhcpQinqEnabled = _CLAPGroupDhcpQinqEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 5, 1, 2),
    _CLAPGroupDhcpQinqEnabled_Type()
)
cLAPGroupDhcpQinqEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLAPGroupDhcpQinqEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupDhcpQinqEnabled.setDescription("This object specifies the QinQ state for this AP group QinQ is used to append an external VLAN tag for client which connected to the AP that belong to this AP Group - A value of 'true' indicates that dhcp QinQ is enabled. - A value of 'false indicates that dhcp QinQ is disabled.")


class _CLAPGroupQinqServiceVlanId_Type(Integer32):
    """Custom type cLAPGroupQinqServiceVlanId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4095),
    )


_CLAPGroupQinqServiceVlanId_Type.__name__ = "Integer32"
_CLAPGroupQinqServiceVlanId_Object = MibTableColumn
cLAPGroupQinqServiceVlanId = _CLAPGroupQinqServiceVlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 5, 1, 3),
    _CLAPGroupQinqServiceVlanId_Type()
)
cLAPGroupQinqServiceVlanId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLAPGroupQinqServiceVlanId.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupQinqServiceVlanId.setDescription("This object specifies the QinQ service vlan ID for this AP group")
_CLAPGroupConfigTable_Object = MibTable
cLAPGroupConfigTable = _CLAPGroupConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 6)
)
if mibBuilder.loadTexts:
    cLAPGroupConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupConfigTable.setDescription("A table for configuring general parameters for an AP group")
_CLAPGroupConfigEntry_Object = MibTableRow
cLAPGroupConfigEntry = _CLAPGroupConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 6, 1)
)
cLAPGroupConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLAPGroupName"),
)
if mibBuilder.loadTexts:
    cLAPGroupConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupConfigEntry.setDescription("An entry in cLAPGroupConfigTable for configuring general parameters for an AP group")


class _CLApGroupPreferMode_Type(Integer32):
    """Custom type cLApGroupPreferMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("ipv4", 1),
          ("ipv6", 2),
          ("disable", 3))
    )


_CLApGroupPreferMode_Type.__name__ = "Integer32"
_CLApGroupPreferMode_Object = MibTableColumn
cLApGroupPreferMode = _CLApGroupPreferMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 6, 1, 1),
    _CLApGroupPreferMode_Type()
)
cLApGroupPreferMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLApGroupPreferMode.setStatus("current")
if mibBuilder.loadTexts:
    cLApGroupPreferMode.setDescription("This object specifies prefer-mode of AP-Group.")


class _CLApGroupGlobalWebAuthConfig_Type(TruthValue):
    """Custom type cLApGroupGlobalWebAuthConfig based on TruthValue"""
    defaultValue = 2


_CLApGroupGlobalWebAuthConfig_Type.__name__ = "TruthValue"
_CLApGroupGlobalWebAuthConfig_Object = MibTableColumn
cLApGroupGlobalWebAuthConfig = _CLApGroupGlobalWebAuthConfig_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 6, 1, 2),
    _CLApGroupGlobalWebAuthConfig_Type()
)
cLApGroupGlobalWebAuthConfig.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLApGroupGlobalWebAuthConfig.setStatus("current")
if mibBuilder.loadTexts:
    cLApGroupGlobalWebAuthConfig.setDescription("This object specifies whether the web authentication is set per Ap Group or not. A value of 'true' indicates that webauth is enabled on Ap Group. A value of 'false' indicates that webauth is disabled on Ap Group.")


class _CLApGroupExternalWebAuthUrl_Type(CiscoURLStringOrEmpty):
    """Custom type cLApGroupExternalWebAuthUrl based on CiscoURLStringOrEmpty"""
    defaultValue = OctetString("")


_CLApGroupExternalWebAuthUrl_Type.__name__ = "CiscoURLStringOrEmpty"
_CLApGroupExternalWebAuthUrl_Object = MibTableColumn
cLApGroupExternalWebAuthUrl = _CLApGroupExternalWebAuthUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 2, 6, 1, 3),
    _CLApGroupExternalWebAuthUrl_Type()
)
cLApGroupExternalWebAuthUrl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLApGroupExternalWebAuthUrl.setStatus("current")
if mibBuilder.loadTexts:
    cLApGroupExternalWebAuthUrl.setDescription("This object specifies the URL to which the client webpage will be directed for authentication when a client joins the WLAN part of an AP group.")
_CiscoLwappWlan11uConfig_ObjectIdentity = ObjectIdentity
ciscoLwappWlan11uConfig = _CiscoLwappWlan11uConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3)
)
_CLWlan11uTable_Object = MibTable
cLWlan11uTable = _CLWlan11uTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cLWlan11uTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uTable.setDescription("This table represents the generic 802.11u configuration for a particular WLAN in a controller. This table has a one-to-one relationship with cLWlanConfigTable. There exist a row in this table corresponding to each row representing a WLAN in cLWlanConfigTable.")
_CLWlan11uEntry_Object = MibTableRow
cLWlan11uEntry = _CLWlan11uEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 1, 1)
)
cLWlan11uEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanIndex"),
)
if mibBuilder.loadTexts:
    cLWlan11uEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uEntry.setDescription("Each entry in this table represents the generic 802.11u configuration for a WLAN.")


class _CLWlan11uStatus_Type(TruthValue):
    """Custom type cLWlan11uStatus based on TruthValue"""
    defaultValue = 2


_CLWlan11uStatus_Type.__name__ = "TruthValue"
_CLWlan11uStatus_Object = MibTableColumn
cLWlan11uStatus = _CLWlan11uStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 1, 1, 1),
    _CLWlan11uStatus_Type()
)
cLWlan11uStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlan11uStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uStatus.setDescription("This object is used to configure the 802.11u support for this WLAN. A value of 'true' indicates that 802.11u support is enabled for this WLAN and a value of 'false' indicates that the support is disabled for this WLAN.")


class _CLWlan11uInternetAccess_Type(TruthValue):
    """Custom type cLWlan11uInternetAccess based on TruthValue"""
    defaultValue = 1


_CLWlan11uInternetAccess_Type.__name__ = "TruthValue"
_CLWlan11uInternetAccess_Object = MibTableColumn
cLWlan11uInternetAccess = _CLWlan11uInternetAccess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 1, 1, 2),
    _CLWlan11uInternetAccess_Type()
)
cLWlan11uInternetAccess.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlan11uInternetAccess.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uInternetAccess.setDescription("This object is used to configure the internet access with respect to 802.11u feature for this WLAN. A value of 'true' indicates that internet access is enabled for this WLAN and a value of 'false' indicates that the internet access is disabled for this WLAN.")


class _CLWlan11uNetworkType_Type(Integer32):
    """Custom type cLWlan11uNetworkType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              255)
        )
    )
    namedValues = NamedValues(
        *(("invalid", 1),
          ("private", 2),
          ("privateWithGuestAccess", 3),
          ("chargeablePublicNetwork", 4),
          ("freePublicNetwork", 5),
          ("testOrEquipment", 6),
          ("wildcard", 7),
          ("personnalDeviceNetwork", 8),
          ("emgerencyServiceOnlyNetwork", 9),
          ("notConfigured", 255))
    )


_CLWlan11uNetworkType_Type.__name__ = "Integer32"
_CLWlan11uNetworkType_Object = MibTableColumn
cLWlan11uNetworkType = _CLWlan11uNetworkType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 1, 1, 3),
    _CLWlan11uNetworkType_Type()
)
cLWlan11uNetworkType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlan11uNetworkType.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uNetworkType.setDescription("This object indicates the network type with respect to 802.11u feature , for this WLAN. invalid (1) : Invalid network type. private(2) : Non-authorized users are not permitted on this network. privateWithGuestAccess(3) : Private network but guest accounts area available. chargeablePublicNetwork(4) : The network is accessible to anyone, however, access to the network requires payment. freePublicNetwork(5) : The network is accessible to anyone and no charges apply for the network use. testOrEquipment(6) : The network is used for test or experimental purposes only. wildcard(6) : Wildcard network type. personnalDeviceNetwork(8) : The network is accessible only by Personnal Device. emgerencyServiceOnlyNetwork(9) : Emergency Service network Type.")


class _CLWlan11uVenueGroup_Type(Integer32):
    """Custom type cLWlan11uVenueGroup based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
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
        *(("unspecified", 1),
          ("assembly", 2),
          ("business", 3),
          ("educational", 4),
          ("factoryAndIndustrial", 5),
          ("institutional", 6),
          ("mercantile", 7),
          ("residential", 8),
          ("storage", 9),
          ("utilityAndMisc", 10),
          ("vehicular", 11),
          ("outdoor", 12))
    )


_CLWlan11uVenueGroup_Type.__name__ = "Integer32"
_CLWlan11uVenueGroup_Object = MibTableColumn
cLWlan11uVenueGroup = _CLWlan11uVenueGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 1, 1, 4),
    _CLWlan11uVenueGroup_Type()
)
cLWlan11uVenueGroup.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlan11uVenueGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cLWlan11uVenueGroup.setDescription("This object indicates the venue group with respect to 802.11u feature , for this WLAN.")


class _CLWlan11uVenueType_Type(Integer32):
    """Custom type cLWlan11uVenueType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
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
        *(("unspecified", 1),
          ("assembly", 2),
          ("business", 3),
          ("educational", 4),
          ("factoryAndIndustrial", 5),
          ("institutional", 6),
          ("mercantile", 7),
          ("residential", 8),
          ("storage", 9),
          ("utilityAndMisc", 10),
          ("vehicular", 11),
          ("outdoor", 12))
    )


_CLWlan11uVenueType_Type.__name__ = "Integer32"
_CLWlan11uVenueType_Object = MibTableColumn
cLWlan11uVenueType = _CLWlan11uVenueType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 1, 1, 5),
    _CLWlan11uVenueType_Type()
)
cLWlan11uVenueType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlan11uVenueType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cLWlan11uVenueType.setDescription("This object indicates the venue type within a particular venue group, with respect to 802.11u feature , for this WLAN. The Venue group-Venue Type relationship is per the following table: Venue Group Venue Type Code Venue Description =========== =============== ================= 0 0 Unspecified 0 1-255 Reserved 1 0 Unspecified Assembly 1 1 Arena 1 2 Stadium 1 3 Passenger Terminal (e.g., airport, port, bus station, ferry terminal, train station) 1 4 Amphitheater 1 5 Amusement Park 1 6 Place of Worship 1 7 Convention Center 1 8 Library 1 9 Museum 1 10 Restaurant 1 11 Theater 1 12 Bar 1 13 Coffee Shop 1 14 Zoo or Aquarium 1 15 Emergency Coordination Center 1 16-255 Reserved 2 0 Unspecified Business 2 1 Doctor or Dentist office 2 2 Bank 2 3 Fire Station 2 4 Police Station 2 6 Post Office 2 7 Professional Office 2 8 Research and Development Facility 2 9 Attorney Office 2 10-255 Reserved 3 0 Unspecified Educational 3 1 School, Primary 3 2 School, Secondary 3 3 University or College 3 4-255 Reserved 4 0 Unspecified Factory and Industrial 4 1 Factory 4 2-255 Reserved 5 0 Unspecified Institutional 5 1 Hospital 5 2 Long-Term Care Facility (e.g., Nursing home, Hospice, etc.) 5 3 Alcohol and Drug Re-habilitation Center 5 4 Group Home 5 5 Prison or Jail 5 6-255 Reserved 6 0 Unspecified Mercantile 6 1 Retail Store 6 2 Grocery Market 6 3 Automotive Service Station 6 4-255 Reserved 7 0 Unspecified Residential 7 1 Hotel or Motel 7 2 Dormitory 7 3 Boarding House 7 4-255 Reserved 8 0-255 Reserved 9 0-255 Reserved 10 0 Unspecified Vehicular 10 1 Automobile or Truck 10 2 Airplane 10 3 Bus 10 4 Ferry 10 5 Ship or Boat 10 6 Train 10 7-255 Reserved 11 0 Unspecified Outdoor 11 1 Muni-mesh Network 11 2 City Park 11 3-255 Reserved")


class _CLWlan11uVenueName_Type(SnmpAdminString):
    """Custom type cLWlan11uVenueName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CLWlan11uVenueName_Type.__name__ = "SnmpAdminString"
_CLWlan11uVenueName_Object = MibTableColumn
cLWlan11uVenueName = _CLWlan11uVenueName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 1, 1, 6),
    _CLWlan11uVenueName_Type()
)
cLWlan11uVenueName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlan11uVenueName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cLWlan11uVenueName.setDescription("This is the venue name defined for this WLAN with respect to 802.11u feature.")
_CLWlan11uHessid_Type = MacAddress
_CLWlan11uHessid_Object = MibTableColumn
cLWlan11uHessid = _CLWlan11uHessid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 1, 1, 8),
    _CLWlan11uHessid_Type()
)
cLWlan11uHessid.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlan11uHessid.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uHessid.setDescription("This object is used to configure the Hessid for this WLAN.")


class _CLWlan11uNetworkAuthType_Type(Integer32):
    """Custom type cLWlan11uNetworkAuthType based on Integer32"""
    defaultValue = 5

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
        *(("acceptance", 1),
          ("enrollment", 2),
          ("redirection", 3),
          ("dnsRedirection", 4),
          ("notConfigured", 5))
    )


_CLWlan11uNetworkAuthType_Type.__name__ = "Integer32"
_CLWlan11uNetworkAuthType_Object = MibTableColumn
cLWlan11uNetworkAuthType = _CLWlan11uNetworkAuthType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 1, 1, 9),
    _CLWlan11uNetworkAuthType_Type()
)
cLWlan11uNetworkAuthType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlan11uNetworkAuthType.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uNetworkAuthType.setDescription("This object is used to configure the NetworkAuthType for a WLAN")


class _CLWlan11uIpAddressAvailIpv4_Type(Integer32):
    """Custom type cLWlan11uIpAddressAvailIpv4 based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8)
        )
    )
    namedValues = NamedValues(
        *(("notAvailable", 1),
          ("public", 2),
          ("portRestricted", 3),
          ("singleNATPrivate", 4),
          ("doubleNATPrivate", 5),
          ("portRestrictedAndSingleNATPrivate", 6),
          ("portRestrictedAndDoubleNATPrivate", 7),
          ("unKnown", 8))
    )


_CLWlan11uIpAddressAvailIpv4_Type.__name__ = "Integer32"
_CLWlan11uIpAddressAvailIpv4_Object = MibTableColumn
cLWlan11uIpAddressAvailIpv4 = _CLWlan11uIpAddressAvailIpv4_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 1, 1, 10),
    _CLWlan11uIpAddressAvailIpv4_Type()
)
cLWlan11uIpAddressAvailIpv4.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlan11uIpAddressAvailIpv4.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uIpAddressAvailIpv4.setDescription("This object represents the IPv4 Address Availability.")


class _CLWlan11uIpAddressAvailIpv6_Type(Integer32):
    """Custom type cLWlan11uIpAddressAvailIpv6 based on Integer32"""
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
        *(("notAvailable", 1),
          ("available", 2),
          ("unKnown", 3))
    )


_CLWlan11uIpAddressAvailIpv6_Type.__name__ = "Integer32"
_CLWlan11uIpAddressAvailIpv6_Object = MibTableColumn
cLWlan11uIpAddressAvailIpv6 = _CLWlan11uIpAddressAvailIpv6_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 1, 1, 11),
    _CLWlan11uIpAddressAvailIpv6_Type()
)
cLWlan11uIpAddressAvailIpv6.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlan11uIpAddressAvailIpv6.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uIpAddressAvailIpv6.setDescription("This object represents the IPv6 Address Availability.")
_CLWlan11uOuiTable_Object = MibTable
cLWlan11uOuiTable = _CLWlan11uOuiTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cLWlan11uOuiTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uOuiTable.setDescription("This table represents the OUI (organizational unique identifier) configuration for a particular WLAN. OUIs are assigned by IEEE. A WLAN can have up to 32 OUIs defined. OUI configuration per WLAN is required for the 802.11u feature to work. Rows are added or deleted by explicit management actions initiated by the user from a network management station through the cLWlan11uOuiRowStatus object.")
_CLWlan11uOuiEntry_Object = MibTableRow
cLWlan11uOuiEntry = _CLWlan11uOuiEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 2, 1)
)
cLWlan11uOuiEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanIndex"),
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlan11uOuiIndex"),
)
if mibBuilder.loadTexts:
    cLWlan11uOuiEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uOuiEntry.setDescription("Each entry in this table represents the OUI (organizational unique identifier) configuration for a particular WLAN. OUIs are assigned by IEEE. A WLAN can have up to 32 OUIs defined. OUI configuration per WLAN is required for the 802.11u feature to work.")
_CLWlan11uOuiIndex_Type = Unsigned32
_CLWlan11uOuiIndex_Object = MibTableColumn
cLWlan11uOuiIndex = _CLWlan11uOuiIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 2, 1, 1),
    _CLWlan11uOuiIndex_Type()
)
cLWlan11uOuiIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLWlan11uOuiIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uOuiIndex.setDescription("This object uniquely identifies one instance of a OUI on a WLAN.Each WLAN can have up to 32 OUIs defined. Each OUI should be unique.")


class _CLWlan11uOui_Type(OctetString):
    """Custom type cLWlan11uOui based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(6, 6),
        ValueSizeConstraint(10, 10),
    )


_CLWlan11uOui_Type.__name__ = "OctetString"
_CLWlan11uOui_Object = MibTableColumn
cLWlan11uOui = _CLWlan11uOui_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 2, 1, 2),
    _CLWlan11uOui_Type()
)
cLWlan11uOui.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11uOui.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uOui.setDescription("The OUI field is a public OUI assigned by the IEEE. Each OUI identifies a roaming consortium (group of SSPs with inter-SSP roaming agreement) or a single SSP.WLAN can have up to 32 OUIs defined. Each OUI defined for a WLAN should be unique. For example the value for Cisco is 004096.")


class _CLWlan11uOuiIsBeacon_Type(TruthValue):
    """Custom type cLWlan11uOuiIsBeacon based on TruthValue"""
    defaultValue = 2


_CLWlan11uOuiIsBeacon_Type.__name__ = "TruthValue"
_CLWlan11uOuiIsBeacon_Object = MibTableColumn
cLWlan11uOuiIsBeacon = _CLWlan11uOuiIsBeacon_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 2, 1, 3),
    _CLWlan11uOuiIsBeacon_Type()
)
cLWlan11uOuiIsBeacon.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11uOuiIsBeacon.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uOuiIsBeacon.setDescription("This object is used to configure this particular OUI as one of the beacon OUIs. Beacon can carry at most 3 OUIs. User should be able to select 0-3 OUIs (from the already configured OUIs for this WLAN). A value of 'true' indicates that this OUI would be carried in beacon. A value of 'false' indicates that this OUI is not a beacon OUI.")
_CLWlan11uOuiRowStatus_Type = RowStatus
_CLWlan11uOuiRowStatus_Object = MibTableColumn
cLWlan11uOuiRowStatus = _CLWlan11uOuiRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 2, 1, 4),
    _CLWlan11uOuiRowStatus_Type()
)
cLWlan11uOuiRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11uOuiRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uOuiRowStatus.setDescription("Row Status for creation/deletion of a particular OUI entry in the table.")


class _CLWlan11uOuiStorageType_Type(StorageType):
    """Custom type cLWlan11uOuiStorageType based on StorageType"""
    defaultValue = 3


_CLWlan11uOuiStorageType_Type.__name__ = "StorageType"
_CLWlan11uOuiStorageType_Object = MibTableColumn
cLWlan11uOuiStorageType = _CLWlan11uOuiStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 2, 1, 5),
    _CLWlan11uOuiStorageType_Type()
)
cLWlan11uOuiStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11uOuiStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uOuiStorageType.setDescription("This object represnts the storage type for this conceptual row.")
_CLWlan11uRealmTable_Object = MibTable
cLWlan11uRealmTable = _CLWlan11uRealmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 3)
)
if mibBuilder.loadTexts:
    cLWlan11uRealmTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uRealmTable.setDescription("This table represents the realm (NAI) details per WLAN. In order to provide roaming services, it is necessary to have a standardized method for identifying users. NAI is the user identity submitted by the client during network authentication. Each realm entry should be unique.")
_CLWlan11uRealmEntry_Object = MibTableRow
cLWlan11uRealmEntry = _CLWlan11uRealmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 3, 1)
)
cLWlan11uRealmEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanIndex"),
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlan11uRealmIndex"),
)
if mibBuilder.loadTexts:
    cLWlan11uRealmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uRealmEntry.setDescription("Each entry in this table represents the realm (NAI) configuration for a particular WLAN.A WLAN can have up to 32 realm defined")


class _CLWlan11uRealmIndex_Type(Unsigned32):
    """Custom type cLWlan11uRealmIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 128),
    )


_CLWlan11uRealmIndex_Type.__name__ = "Unsigned32"
_CLWlan11uRealmIndex_Object = MibTableColumn
cLWlan11uRealmIndex = _CLWlan11uRealmIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 3, 1, 1),
    _CLWlan11uRealmIndex_Type()
)
cLWlan11uRealmIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLWlan11uRealmIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uRealmIndex.setDescription("This object specifies, one instance of a realm EAP entry (NAI) on a WLAN. Each realm entry should be unique.")


class _CLWlan11uRealmName_Type(SnmpAdminString):
    """Custom type cLWlan11uRealmName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 128),
    )


_CLWlan11uRealmName_Type.__name__ = "SnmpAdminString"
_CLWlan11uRealmName_Object = MibTableColumn
cLWlan11uRealmName = _CLWlan11uRealmName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 3, 1, 2),
    _CLWlan11uRealmName_Type()
)
cLWlan11uRealmName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11uRealmName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uRealmName.setDescription("This object represents the NAI name. In order to provide roaming services, it is necessary to have a standardized method for identifying users. NAI is the user identity submitted by the client during network authentication. In roaming, the purpose of the NAI is to identify the user as well as to assist in the routing of the authentication request. Please note that the NAI may not necessarily be the same as the user's e-mail address or the user identity submitted in an application layer authentication.")
_CLWlan11uRealmRowStatus_Type = RowStatus
_CLWlan11uRealmRowStatus_Object = MibTableColumn
cLWlan11uRealmRowStatus = _CLWlan11uRealmRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 3, 1, 3),
    _CLWlan11uRealmRowStatus_Type()
)
cLWlan11uRealmRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11uRealmRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uRealmRowStatus.setDescription("Row Status for creation/deletion of a particular realm entry (NAI)from the table")
_CLWlan11uRealmEapTable_Object = MibTable
cLWlan11uRealmEapTable = _CLWlan11uRealmEapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 4)
)
if mibBuilder.loadTexts:
    cLWlan11uRealmEapTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uRealmEapTable.setDescription("This table represents the EAP method configured per realm for a particular WLAN. A realm can have up to 4 EAP method defined. The EAP method supported are LEAP,PEAP,EAP-FAST and EAP-TLS.")
_CLWlan11uRealmEapEntry_Object = MibTableRow
cLWlan11uRealmEapEntry = _CLWlan11uRealmEapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 4, 1)
)
cLWlan11uRealmEapEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanIndex"),
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlan11uRealmIndex"),
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlan11uRealmEapIndex"),
)
if mibBuilder.loadTexts:
    cLWlan11uRealmEapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uRealmEapEntry.setDescription("Each entry in this table represents the EAP method configured per realm for a particular WLAN. A realm can have up to 4 EAP method defined. The EAP method supported are LEAP,PEAP,EAP-FAST and EAP-TLS.")


class _CLWlan11uRealmEapIndex_Type(Unsigned32):
    """Custom type cLWlan11uRealmEapIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4),
    )


_CLWlan11uRealmEapIndex_Type.__name__ = "Unsigned32"
_CLWlan11uRealmEapIndex_Object = MibTableColumn
cLWlan11uRealmEapIndex = _CLWlan11uRealmEapIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 4, 1, 1),
    _CLWlan11uRealmEapIndex_Type()
)
cLWlan11uRealmEapIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLWlan11uRealmEapIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uRealmEapIndex.setDescription("This object uniquely identifies one instance of a EAP entry configured per a realm for a particular WLAN.")


class _CLWlan11uRealmEapMethod_Type(Integer32):
    """Custom type cLWlan11uRealmEapMethod based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("leap", 2),
          ("peap", 3),
          ("eapTls", 4),
          ("eapFast", 5),
          ("eapSim", 6),
          ("eapTtls", 7),
          ("eapAka", 8))
    )


_CLWlan11uRealmEapMethod_Type.__name__ = "Integer32"
_CLWlan11uRealmEapMethod_Object = MibTableColumn
cLWlan11uRealmEapMethod = _CLWlan11uRealmEapMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 4, 1, 2),
    _CLWlan11uRealmEapMethod_Type()
)
cLWlan11uRealmEapMethod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11uRealmEapMethod.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uRealmEapMethod.setDescription("This object represents the EAP method defined.")
_CLWlan11uRealmEapRowStatus_Type = RowStatus
_CLWlan11uRealmEapRowStatus_Object = MibTableColumn
cLWlan11uRealmEapRowStatus = _CLWlan11uRealmEapRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 4, 1, 3),
    _CLWlan11uRealmEapRowStatus_Type()
)
cLWlan11uRealmEapRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11uRealmEapRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uRealmEapRowStatus.setDescription("Row Status for creation/deletion of a particular EAP entry from the table")
_CLWlan11uRealmEapAuthTable_Object = MibTable
cLWlan11uRealmEapAuthTable = _CLWlan11uRealmEapAuthTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 5)
)
if mibBuilder.loadTexts:
    cLWlan11uRealmEapAuthTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uRealmEapAuthTable.setDescription("This table represents the authentication method details configured per EAP method for particular realm. There can be up to 10 authentication configuration entries per EAP method.")
_CLWlan11uRealmEapAuthEntry_Object = MibTableRow
cLWlan11uRealmEapAuthEntry = _CLWlan11uRealmEapAuthEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 5, 1)
)
cLWlan11uRealmEapAuthEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanIndex"),
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlan11uRealmIndex"),
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlan11uRealmEapIndex"),
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlan11uRealmEapAuthIndex"),
)
if mibBuilder.loadTexts:
    cLWlan11uRealmEapAuthEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uRealmEapAuthEntry.setDescription("Each entry in this table represents the authentication method details configured per EAP method for particular realm. There can be up to 10 authentication configuration entries per EAP method.")


class _CLWlan11uRealmEapAuthIndex_Type(Unsigned32):
    """Custom type cLWlan11uRealmEapAuthIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CLWlan11uRealmEapAuthIndex_Type.__name__ = "Unsigned32"
_CLWlan11uRealmEapAuthIndex_Object = MibTableColumn
cLWlan11uRealmEapAuthIndex = _CLWlan11uRealmEapAuthIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 5, 1, 1),
    _CLWlan11uRealmEapAuthIndex_Type()
)
cLWlan11uRealmEapAuthIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLWlan11uRealmEapAuthIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uRealmEapAuthIndex.setDescription("This object uniquely identifies one instance of a auth entry configured per a EAP for a particular WLAN.")


class _CLWlan11uRealmEapAuthMethod_Type(Integer32):
    """Custom type cLWlan11uRealmEapAuthMethod based on Integer32"""
    defaultValue = 1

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
        *(("nonEapInnerAuthType", 1),
          ("innerAuthEapType", 2),
          ("credentialType", 3),
          ("tunneledEapCredentialType", 4))
    )


_CLWlan11uRealmEapAuthMethod_Type.__name__ = "Integer32"
_CLWlan11uRealmEapAuthMethod_Object = MibTableColumn
cLWlan11uRealmEapAuthMethod = _CLWlan11uRealmEapAuthMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 5, 1, 2),
    _CLWlan11uRealmEapAuthMethod_Type()
)
cLWlan11uRealmEapAuthMethod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11uRealmEapAuthMethod.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uRealmEapAuthMethod.setDescription("This object represents the authentication method defined.")


class _CLWlan11uRealmEapAuthParam_Type(Integer32):
    """Custom type cLWlan11uRealmEapAuthParam based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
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
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              22)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("pap", 2),
          ("chap", 3),
          ("mschap", 4),
          ("mschapV2", 5),
          ("leap", 6),
          ("peap", 7),
          ("eapTls", 8),
          ("eapFast", 9),
          ("eapSim", 10),
          ("eapTtls", 11),
          ("eapAka", 12),
          ("sim", 13),
          ("usim", 14),
          ("nfcSecure", 15),
          ("hardwareToken", 16),
          ("softToken", 17),
          ("certificate", 18),
          ("usernamePassword", 19),
          ("reserved", 20),
          ("anonynous", 21),
          ("vendorSpecific", 22))
    )


_CLWlan11uRealmEapAuthParam_Type.__name__ = "Integer32"
_CLWlan11uRealmEapAuthParam_Object = MibTableColumn
cLWlan11uRealmEapAuthParam = _CLWlan11uRealmEapAuthParam_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 5, 1, 3),
    _CLWlan11uRealmEapAuthParam_Type()
)
cLWlan11uRealmEapAuthParam.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11uRealmEapAuthParam.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uRealmEapAuthParam.setDescription("This object represents the authentication parameter defined for a particular authentication method. The Autentication Parameter and the Authentication Method relationship as follows Method Parameter Description =========== =============== ================= 1 1 Reserved 1 2 PAP 1 3 CHAP 1 4 MSCHAP 1 5 MSCHAPV2 2 6 LEAP 2 7 PEAP 2 8 EAP-TLS 2 9 EAP-FAST 2 10 EAP-SIM 2 11 EAP-TTLS 2 12 EAP-AKA 3 13 SIM 3 14 USIM 3 15 NFCSECURE 3 16 HARDWARE TOKEN 3 17 SOFT TOKEN 3 18 CERTIFICATE 3 19 USERNAME PASSWORD 3 20 RESERVED 3 21 Anonynous 3 22 Vendor Specific")


class _CLWlan11uRealmEapAuthCredentialType_Type(Integer32):
    """Custom type cLWlan11uRealmEapAuthCredentialType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10)
        )
    )
    namedValues = NamedValues(
        *(("sim", 1),
          ("usim", 2),
          ("nfcSecure", 3),
          ("hardwareToken", 4),
          ("softToken", 5),
          ("certificate", 6),
          ("usernamePassword", 7),
          ("reserved", 8),
          ("anonynous", 9),
          ("vendorSpecific", 10))
    )


_CLWlan11uRealmEapAuthCredentialType_Type.__name__ = "Integer32"
_CLWlan11uRealmEapAuthCredentialType_Object = MibTableColumn
cLWlan11uRealmEapAuthCredentialType = _CLWlan11uRealmEapAuthCredentialType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 5, 1, 4),
    _CLWlan11uRealmEapAuthCredentialType_Type()
)
cLWlan11uRealmEapAuthCredentialType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11uRealmEapAuthCredentialType.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uRealmEapAuthCredentialType.setDescription("This is the credential type defined for a particular authentication method.")
_CLWlan11uRealmEapAuthRowStatus_Type = RowStatus
_CLWlan11uRealmEapAuthRowStatus_Object = MibTableColumn
cLWlan11uRealmEapAuthRowStatus = _CLWlan11uRealmEapAuthRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 5, 1, 5),
    _CLWlan11uRealmEapAuthRowStatus_Type()
)
cLWlan11uRealmEapAuthRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11uRealmEapAuthRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uRealmEapAuthRowStatus.setDescription("Row Status for creation/deletion of a particular auth entry from the table")
_CLWlan11uDomainTable_Object = MibTable
cLWlan11uDomainTable = _CLWlan11uDomainTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 6)
)
if mibBuilder.loadTexts:
    cLWlan11uDomainTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uDomainTable.setDescription("This table represents the Domain Entry configuration for a particular WLAN in a controller. Rows are added or deleted by explicit management actions initiated by the user from a network management station through the cLWlan11uDomainRowStatus object")
_CLWlan11uDomainEntry_Object = MibTableRow
cLWlan11uDomainEntry = _CLWlan11uDomainEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 6, 1)
)
cLWlan11uDomainEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanIndex"),
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlan11uDomainIndex"),
)
if mibBuilder.loadTexts:
    cLWlan11uDomainEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uDomainEntry.setDescription("Each entry in this table represents the Domain configuration for a particular WLAN. A WLAN can have up to 10 domains defined.")


class _CLWlan11uDomainIndex_Type(Unsigned32):
    """Custom type cLWlan11uDomainIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CLWlan11uDomainIndex_Type.__name__ = "Unsigned32"
_CLWlan11uDomainIndex_Object = MibTableColumn
cLWlan11uDomainIndex = _CLWlan11uDomainIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 6, 1, 1),
    _CLWlan11uDomainIndex_Type()
)
cLWlan11uDomainIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLWlan11uDomainIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uDomainIndex.setDescription("This object uniquely identifies one instance of a Domain on a WLAN.Each WLAN can have up to 10 Domains defined. Each Domain should be unique.")


class _CLWlan11uDomainName_Type(SnmpAdminString):
    """Custom type cLWlan11uDomainName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CLWlan11uDomainName_Type.__name__ = "SnmpAdminString"
_CLWlan11uDomainName_Object = MibTableColumn
cLWlan11uDomainName = _CLWlan11uDomainName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 6, 1, 2),
    _CLWlan11uDomainName_Type()
)
cLWlan11uDomainName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11uDomainName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uDomainName.setDescription("This object represents the domain name for this particular Index.")
_CLWlan11uDomainRowStatus_Type = RowStatus
_CLWlan11uDomainRowStatus_Object = MibTableColumn
cLWlan11uDomainRowStatus = _CLWlan11uDomainRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 6, 1, 3),
    _CLWlan11uDomainRowStatus_Type()
)
cLWlan11uDomainRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11uDomainRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11uDomainRowStatus.setDescription("Row Status for creation/deletion of a particular Domain entry in the table.")
_CLWlan11u3gppTable_Object = MibTable
cLWlan11u3gppTable = _CLWlan11u3gppTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 7)
)
if mibBuilder.loadTexts:
    cLWlan11u3gppTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11u3gppTable.setDescription("This table represents the 3gpp info configuration for a particular WLAN in a controller. Rows are added or deleted by explicit management actions initiated by the user from a network management station through the cLWlan11u3gppRowStatus object")
_CLWlan11u3gppEntry_Object = MibTableRow
cLWlan11u3gppEntry = _CLWlan11u3gppEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 7, 1)
)
cLWlan11u3gppEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanIndex"),
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlan11u3gppIndex"),
)
if mibBuilder.loadTexts:
    cLWlan11u3gppEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11u3gppEntry.setDescription("Each entry in this table represents the Domain configuration for a particular WLAN. A WLAN can have up to 32 operator defined.")


class _CLWlan11u3gppIndex_Type(Unsigned32):
    """Custom type cLWlan11u3gppIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CLWlan11u3gppIndex_Type.__name__ = "Unsigned32"
_CLWlan11u3gppIndex_Object = MibTableColumn
cLWlan11u3gppIndex = _CLWlan11u3gppIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 7, 1, 1),
    _CLWlan11u3gppIndex_Type()
)
cLWlan11u3gppIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLWlan11u3gppIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11u3gppIndex.setDescription("This object uniquely identifies one instance of a 3gpp on a WLAN.Each WLAN can have up to 32 3gpps defined. Each 3gpp should be unique.")
_CLWlan11u3gppCountryCode_Type = OctetString
_CLWlan11u3gppCountryCode_Object = MibTableColumn
cLWlan11u3gppCountryCode = _CLWlan11u3gppCountryCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 7, 1, 2),
    _CLWlan11u3gppCountryCode_Type()
)
cLWlan11u3gppCountryCode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11u3gppCountryCode.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11u3gppCountryCode.setDescription("This is the Language defined for this 3gpp Index.")
_CLWlan11u3gppNetworkCode_Type = OctetString
_CLWlan11u3gppNetworkCode_Object = MibTableColumn
cLWlan11u3gppNetworkCode = _CLWlan11u3gppNetworkCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 7, 1, 3),
    _CLWlan11u3gppNetworkCode_Type()
)
cLWlan11u3gppNetworkCode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11u3gppNetworkCode.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11u3gppNetworkCode.setDescription("This is the Language defined for this 3gpp Index.")
_CLWlan11u3gppRowStatus_Type = RowStatus
_CLWlan11u3gppRowStatus_Object = MibTableColumn
cLWlan11u3gppRowStatus = _CLWlan11u3gppRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 3, 7, 1, 4),
    _CLWlan11u3gppRowStatus_Type()
)
cLWlan11u3gppRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlan11u3gppRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlan11u3gppRowStatus.setDescription("Row Status for creation/deletion of a particular 3gpp entry in the table.")
_CiscoLwappWlanServiceAdvertisementConfig_ObjectIdentity = ObjectIdentity
ciscoLwappWlanServiceAdvertisementConfig = _CiscoLwappWlanServiceAdvertisementConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 4)
)
_CLWlanServiceAdvertisementTable_Object = MibTable
cLWlanServiceAdvertisementTable = _CLWlanServiceAdvertisementTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cLWlanServiceAdvertisementTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanServiceAdvertisementTable.setDescription("This table represents the generic service advertisement configuration for a particular WLAN in a controller. This table has a one-to-one relationship with cLWlanConfigTable. There exist a row in this table corresponding to each row representing a WLAN in cLWlanConfigTable.")
_CLWlanServiceAdvertisementEntry_Object = MibTableRow
cLWlanServiceAdvertisementEntry = _CLWlanServiceAdvertisementEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 4, 1, 1)
)
cLWlanServiceAdvertisementEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanIndex"),
)
if mibBuilder.loadTexts:
    cLWlanServiceAdvertisementEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanServiceAdvertisementEntry.setDescription("Each entry in this table represents the generic 802.11u configuration for a WLAN.")


class _CLWlanServiceAdvertisementStatus_Type(TruthValue):
    """Custom type cLWlanServiceAdvertisementStatus based on TruthValue"""
    defaultValue = 2


_CLWlanServiceAdvertisementStatus_Type.__name__ = "TruthValue"
_CLWlanServiceAdvertisementStatus_Object = MibTableColumn
cLWlanServiceAdvertisementStatus = _CLWlanServiceAdvertisementStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 4, 1, 1, 1),
    _CLWlanServiceAdvertisementStatus_Type()
)
cLWlanServiceAdvertisementStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanServiceAdvertisementStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanServiceAdvertisementStatus.setDescription("This object represents the MSAP status for this WLAN. A value of true enables MSAP for this WLAN. A value of false disbales MSAP for this WLAN.")


class _CLWlanServiceAdvertisementMsapServerIndex_Type(Unsigned32):
    """Custom type cLWlanServiceAdvertisementMsapServerIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CLWlanServiceAdvertisementMsapServerIndex_Type.__name__ = "Unsigned32"
_CLWlanServiceAdvertisementMsapServerIndex_Object = MibTableColumn
cLWlanServiceAdvertisementMsapServerIndex = _CLWlanServiceAdvertisementMsapServerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 4, 1, 1, 5),
    _CLWlanServiceAdvertisementMsapServerIndex_Type()
)
cLWlanServiceAdvertisementMsapServerIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanServiceAdvertisementMsapServerIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanServiceAdvertisementMsapServerIndex.setDescription("This object represents the Index for the MSAP Server.")
_CiscoLwappWlanHotSpot2Config_ObjectIdentity = ObjectIdentity
ciscoLwappWlanHotSpot2Config = _CiscoLwappWlanHotSpot2Config_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 5)
)
_CLWlanHotSpot2OperatorTable_Object = MibTable
cLWlanHotSpot2OperatorTable = _CLWlanHotSpot2OperatorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cLWlanHotSpot2OperatorTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanHotSpot2OperatorTable.setDescription("This table represents the Operator configuration for a particular WLAN in a controller. Rows are added or deleted by explicit management actions initiated by the user from a network management station through the cLWlanHotSpot2OperatorRowStatus object")
_CLWlanHotSpot2OperatorEntry_Object = MibTableRow
cLWlanHotSpot2OperatorEntry = _CLWlanHotSpot2OperatorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 5, 1, 1)
)
cLWlanHotSpot2OperatorEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanIndex"),
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanHotSpot2OperatorIndex"),
)
if mibBuilder.loadTexts:
    cLWlanHotSpot2OperatorEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanHotSpot2OperatorEntry.setDescription("Each entry in this table represents the Domain configuration for a particular WLAN. A WLAN can have up to 32 operator defined.")


class _CLWlanHotSpot2OperatorIndex_Type(Unsigned32):
    """Custom type cLWlanHotSpot2OperatorIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CLWlanHotSpot2OperatorIndex_Type.__name__ = "Unsigned32"
_CLWlanHotSpot2OperatorIndex_Object = MibTableColumn
cLWlanHotSpot2OperatorIndex = _CLWlanHotSpot2OperatorIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 5, 1, 1, 1),
    _CLWlanHotSpot2OperatorIndex_Type()
)
cLWlanHotSpot2OperatorIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLWlanHotSpot2OperatorIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanHotSpot2OperatorIndex.setDescription("This object uniquely identifies one instance of a Operator on a WLAN.Each WLAN can have up to 32 Operators defined. Each Operator should be unique.")


class _CLWlanHotSpot2OperatorName_Type(SnmpAdminString):
    """Custom type cLWlanHotSpot2OperatorName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CLWlanHotSpot2OperatorName_Type.__name__ = "SnmpAdminString"
_CLWlanHotSpot2OperatorName_Object = MibTableColumn
cLWlanHotSpot2OperatorName = _CLWlanHotSpot2OperatorName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 5, 1, 1, 2),
    _CLWlanHotSpot2OperatorName_Type()
)
cLWlanHotSpot2OperatorName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanHotSpot2OperatorName.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanHotSpot2OperatorName.setDescription("This object represents the Operator name for this particular Index.")


class _CLWlanHotSpot2OperatorLanguage_Type(SnmpAdminString):
    """Custom type cLWlanHotSpot2OperatorLanguage based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 3),
    )


_CLWlanHotSpot2OperatorLanguage_Type.__name__ = "SnmpAdminString"
_CLWlanHotSpot2OperatorLanguage_Object = MibTableColumn
cLWlanHotSpot2OperatorLanguage = _CLWlanHotSpot2OperatorLanguage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 5, 1, 1, 3),
    _CLWlanHotSpot2OperatorLanguage_Type()
)
cLWlanHotSpot2OperatorLanguage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanHotSpot2OperatorLanguage.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanHotSpot2OperatorLanguage.setDescription("This is the Language defined for this Operator Index.")
_CLWlanHotSpot2OperatorRowStatus_Type = RowStatus
_CLWlanHotSpot2OperatorRowStatus_Object = MibTableColumn
cLWlanHotSpot2OperatorRowStatus = _CLWlanHotSpot2OperatorRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 5, 1, 1, 4),
    _CLWlanHotSpot2OperatorRowStatus_Type()
)
cLWlanHotSpot2OperatorRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanHotSpot2OperatorRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanHotSpot2OperatorRowStatus.setDescription("Row Status for creation/deletion of a particular Operator entry in the table.")
_CLWlanHotSpot2PortConfigTable_Object = MibTable
cLWlanHotSpot2PortConfigTable = _CLWlanHotSpot2PortConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 5, 2)
)
if mibBuilder.loadTexts:
    cLWlanHotSpot2PortConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanHotSpot2PortConfigTable.setDescription("This object uniquely identifies one instance of Port-Protocol Configuration on a WLAN.Each WLAN can have up to 10 port configuration defined.Each configuration should be unique.")
_CLWlanHotSpot2PortConfigEntry_Object = MibTableRow
cLWlanHotSpot2PortConfigEntry = _CLWlanHotSpot2PortConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 5, 2, 1)
)
cLWlanHotSpot2PortConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanIndex"),
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanHotSpot2PortConfigIndex"),
)
if mibBuilder.loadTexts:
    cLWlanHotSpot2PortConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanHotSpot2PortConfigEntry.setDescription("Each entry in this table represents the Port-Protocol configuration for a particular WLAN. A WLAN can have up to 10 port configurations defined.")
_CLWlanHotSpot2PortConfigIndex_Type = Unsigned32
_CLWlanHotSpot2PortConfigIndex_Object = MibTableColumn
cLWlanHotSpot2PortConfigIndex = _CLWlanHotSpot2PortConfigIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 5, 2, 1, 1),
    _CLWlanHotSpot2PortConfigIndex_Type()
)
cLWlanHotSpot2PortConfigIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLWlanHotSpot2PortConfigIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanHotSpot2PortConfigIndex.setDescription("This object uniquely identifies one instance of a Port Configuration on a WLAN.Each WLAN can have up to 32 Port Configurations defined.Each Port Configuration should be unique.")


class _CLWlanHotSpot2PortConfigIpProtocol_Type(Integer32):
    """Custom type cLWlanHotSpot2PortConfigIpProtocol based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              6,
              17,
              50)
        )
    )
    namedValues = NamedValues(
        *(("icmp", 1),
          ("ftp", 6),
          ("ikev2", 17),
          ("esp", 50))
    )


_CLWlanHotSpot2PortConfigIpProtocol_Type.__name__ = "Integer32"
_CLWlanHotSpot2PortConfigIpProtocol_Object = MibTableColumn
cLWlanHotSpot2PortConfigIpProtocol = _CLWlanHotSpot2PortConfigIpProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 5, 2, 1, 2),
    _CLWlanHotSpot2PortConfigIpProtocol_Type()
)
cLWlanHotSpot2PortConfigIpProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanHotSpot2PortConfigIpProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanHotSpot2PortConfigIpProtocol.setDescription("This object represents the Port Ip protocol for this index for a WLAN")


class _CLWlanHotSpot2PortConfigPortNumber_Type(Integer32):
    """Custom type cLWlanHotSpot2PortConfigPortNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              20,
              22,
              443,
              500,
              1723,
              4500,
              5060)
        )
    )
    namedValues = NamedValues(
        *(("icmp-esp", 0),
          ("ftp", 20),
          ("ssh", 22),
          ("ttls-vpn", 443),
          ("ikev2", 500),
          ("pptp-vpn", 1723),
          ("ipsec-nat", 4500),
          ("voip", 5060))
    )


_CLWlanHotSpot2PortConfigPortNumber_Type.__name__ = "Integer32"
_CLWlanHotSpot2PortConfigPortNumber_Object = MibTableColumn
cLWlanHotSpot2PortConfigPortNumber = _CLWlanHotSpot2PortConfigPortNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 5, 2, 1, 3),
    _CLWlanHotSpot2PortConfigPortNumber_Type()
)
cLWlanHotSpot2PortConfigPortNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanHotSpot2PortConfigPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanHotSpot2PortConfigPortNumber.setDescription("This object represents the Port Number for this index for a WLAN. This object indicates the Port Number with respect to an IP Protocol. The Protocol Port Number relationship is per the following table: IP Protocol Port Number Description =========== =============== ================= 1 0 ICMP 6 20 FTP 6 22 SSH 6 443 TLS 6 1723 PPTP-VPN 6 5060 VoIP 17 5060 VoIP 17 4500 IKEv 17 500 IKEv2 50 0 ESP")


class _CLWlanHotSpot2PortConfigStatus_Type(Integer32):
    """Custom type cLWlanHotSpot2PortConfigStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("closed", 1),
          ("open", 2),
          ("unknown", 3))
    )


_CLWlanHotSpot2PortConfigStatus_Type.__name__ = "Integer32"
_CLWlanHotSpot2PortConfigStatus_Object = MibTableColumn
cLWlanHotSpot2PortConfigStatus = _CLWlanHotSpot2PortConfigStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 5, 2, 1, 4),
    _CLWlanHotSpot2PortConfigStatus_Type()
)
cLWlanHotSpot2PortConfigStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanHotSpot2PortConfigStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanHotSpot2PortConfigStatus.setDescription("This object represents the Port Status for this instance for a WLAN")
_CLWlanHotSpot2PortConfigRowStatus_Type = RowStatus
_CLWlanHotSpot2PortConfigRowStatus_Object = MibTableColumn
cLWlanHotSpot2PortConfigRowStatus = _CLWlanHotSpot2PortConfigRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 5, 2, 1, 5),
    _CLWlanHotSpot2PortConfigRowStatus_Type()
)
cLWlanHotSpot2PortConfigRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLWlanHotSpot2PortConfigRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanHotSpot2PortConfigRowStatus.setDescription("Row Status for creation/deletion of a particular PortConfig entry in the table.")
_CLWlanHotSpot2ConfigTable_Object = MibTable
cLWlanHotSpot2ConfigTable = _CLWlanHotSpot2ConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 5, 3)
)
if mibBuilder.loadTexts:
    cLWlanHotSpot2ConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanHotSpot2ConfigTable.setDescription("This table represents the generic HotSpot2 configuration for a particular WLAN in a controller. This table has a one-to-one relationship with cLWlanConfigTable. There exist a row in this table corresponding to each row representing a WLAN in cLWlanConfigTable.")
_CLWlanHotSpot2ConfigEntry_Object = MibTableRow
cLWlanHotSpot2ConfigEntry = _CLWlanHotSpot2ConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 5, 3, 1)
)
cLWlanHotSpot2ConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanIndex"),
)
if mibBuilder.loadTexts:
    cLWlanHotSpot2ConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanHotSpot2ConfigEntry.setDescription("Each entry in this table represents the generic HotSpot2 configuration for a WLAN.")


class _CLWlanHotSpot2WanLinkStatus_Type(Integer32):
    """Custom type cLWlanHotSpot2WanLinkStatus based on Integer32"""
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
        *(("linkUp", 1),
          ("linkDown", 2),
          ("linkInTestState", 3),
          ("notConfigured", 4))
    )


_CLWlanHotSpot2WanLinkStatus_Type.__name__ = "Integer32"
_CLWlanHotSpot2WanLinkStatus_Object = MibTableColumn
cLWlanHotSpot2WanLinkStatus = _CLWlanHotSpot2WanLinkStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 5, 3, 1, 1),
    _CLWlanHotSpot2WanLinkStatus_Type()
)
cLWlanHotSpot2WanLinkStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanHotSpot2WanLinkStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanHotSpot2WanLinkStatus.setDescription("This object represents the status of the link with respect to WAN metrics configuration.")


class _CLWlanHotSpot2WanSymLinkStatus_Type(Integer32):
    """Custom type cLWlanHotSpot2WanSymLinkStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("different", 1),
          ("same", 2))
    )


_CLWlanHotSpot2WanSymLinkStatus_Type.__name__ = "Integer32"
_CLWlanHotSpot2WanSymLinkStatus_Object = MibTableColumn
cLWlanHotSpot2WanSymLinkStatus = _CLWlanHotSpot2WanSymLinkStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 5, 3, 1, 2),
    _CLWlanHotSpot2WanSymLinkStatus_Type()
)
cLWlanHotSpot2WanSymLinkStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanHotSpot2WanSymLinkStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanHotSpot2WanSymLinkStatus.setDescription("This object represents the symmetry of the link with respect to WAN metrics configuration. A value of 'different(1)' indicates that link speed is different in uplink and downlink(ex:ADSL). A value of 'same(2)' indicates that link speed is same in uplink and downlink(ex:DSL).")
_CLWlanHotSpot2WanDownLinkSpeed_Type = Unsigned32
_CLWlanHotSpot2WanDownLinkSpeed_Object = MibTableColumn
cLWlanHotSpot2WanDownLinkSpeed = _CLWlanHotSpot2WanDownLinkSpeed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 5, 3, 1, 3),
    _CLWlanHotSpot2WanDownLinkSpeed_Type()
)
cLWlanHotSpot2WanDownLinkSpeed.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanHotSpot2WanDownLinkSpeed.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanHotSpot2WanDownLinkSpeed.setDescription("This object represents the down link speed of WAN Backhaul in kbps.")
_CLWlanHotSpot2WanUpLinkSpeed_Type = Unsigned32
_CLWlanHotSpot2WanUpLinkSpeed_Object = MibTableColumn
cLWlanHotSpot2WanUpLinkSpeed = _CLWlanHotSpot2WanUpLinkSpeed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 5, 3, 1, 4),
    _CLWlanHotSpot2WanUpLinkSpeed_Type()
)
cLWlanHotSpot2WanUpLinkSpeed.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLWlanHotSpot2WanUpLinkSpeed.setStatus("current")
if mibBuilder.loadTexts:
    cLWlanHotSpot2WanUpLinkSpeed.setDescription("This object represents the up link speed of WAN Backhaul in kbps.")
_CiscoLwappAPGroupNasIdConfig_ObjectIdentity = ObjectIdentity
ciscoLwappAPGroupNasIdConfig = _CiscoLwappAPGroupNasIdConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 6)
)
_CLAPGroupNasIdConfigTable_Object = MibTable
cLAPGroupNasIdConfigTable = _CLAPGroupNasIdConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cLAPGroupNasIdConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNasIdConfigTable.setDescription("A table for the configuring NAS-ID for an AP group.")
_CLAPGroupNasIdConfigEntry_Object = MibTableRow
cLAPGroupNasIdConfigEntry = _CLAPGroupNasIdConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 6, 1, 1)
)
cLAPGroupNasIdConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLAPGroupName"),
)
if mibBuilder.loadTexts:
    cLAPGroupNasIdConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNasIdConfigEntry.setDescription("An entry in cLAPGroupNasIdConfigTable for the configuring NAS-ID for an AP group.")
_CLAPGroupNasId_Type = SnmpAdminString
_CLAPGroupNasId_Object = MibTableColumn
cLAPGroupNasId = _CLAPGroupNasId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 6, 1, 1, 1),
    _CLAPGroupNasId_Type()
)
cLAPGroupNasId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLAPGroupNasId.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNasId.setDescription("This object specifies the NAS-ID to this AP group NAS-ID string is sent to radius server by WLC (as radius client) via authentication request, which can be used to classify users to different groups then radius server can reply a customized authentication response")
_CiscoLwappPolicyConfig_ObjectIdentity = ObjectIdentity
ciscoLwappPolicyConfig = _CiscoLwappPolicyConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7)
)
_CLPolicyConfigTable_Object = MibTable
cLPolicyConfigTable = _CLPolicyConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 1)
)
if mibBuilder.loadTexts:
    cLPolicyConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyConfigTable.setDescription("A table for the native Profiling Policies on the Wireless LAN controller. Rows are added or deleted by explicit management actions initiated by the user from a network management station through the cLPolicyRowStatus object.")
_CLPolicyConfigEntry_Object = MibTableRow
cLPolicyConfigEntry = _CLPolicyConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 1, 1)
)
cLPolicyConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLPolicyIndex"),
)
if mibBuilder.loadTexts:
    cLPolicyConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyConfigEntry.setDescription("An entry in cLPolicyConfigTable.")
_CLPolicyIndex_Type = Unsigned32
_CLPolicyIndex_Object = MibTableColumn
cLPolicyIndex = _CLPolicyIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 1, 1, 1),
    _CLPolicyIndex_Type()
)
cLPolicyIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLPolicyIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyIndex.setDescription("This object indicates the Index of the native profiling classification policy configured on the Wireless LAN Controller.")
_CLPolicyName_Type = SnmpAdminString
_CLPolicyName_Object = MibTableColumn
cLPolicyName = _CLPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 1, 1, 2),
    _CLPolicyName_Type()
)
cLPolicyName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyName.setDescription("This object specifies a native profiling classification policy configured on the Wireless LAN Controller.")
_CLPolicyRoleName_Type = SnmpAdminString
_CLPolicyRoleName_Object = MibTableColumn
cLPolicyRoleName = _CLPolicyRoleName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 1, 1, 3),
    _CLPolicyRoleName_Type()
)
cLPolicyRoleName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyRoleName.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyRoleName.setDescription("This object specifies the category of users to which a Policy is to be applied.")


class _CLPolicyEapType_Type(Integer32):
    """Custom type cLPolicyEapType based on Integer32"""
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
        *(("none", 1),
          ("leap", 2),
          ("eapFast", 3),
          ("eapTls", 4),
          ("peap", 5))
    )


_CLPolicyEapType_Type.__name__ = "Integer32"
_CLPolicyEapType_Object = MibTableColumn
cLPolicyEapType = _CLPolicyEapType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 1, 1, 4),
    _CLPolicyEapType_Type()
)
cLPolicyEapType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyEapType.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyEapType.setDescription("This object specifies the EAP type to be applied on client.")
_CLPolicyAclName_Type = SnmpAdminString
_CLPolicyAclName_Object = MibTableColumn
cLPolicyAclName = _CLPolicyAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 1, 1, 5),
    _CLPolicyAclName_Type()
)
cLPolicyAclName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyAclName.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyAclName.setDescription("This object specifies the ACL to be applied on client.")
_CLPolicyVlanId_Type = Unsigned32
_CLPolicyVlanId_Object = MibTableColumn
cLPolicyVlanId = _CLPolicyVlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 1, 1, 6),
    _CLPolicyVlanId_Type()
)
cLPolicyVlanId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyVlanId.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyVlanId.setDescription("This object specifies the VLAN to be applied on client.")


class _CLPolicyQosProfile_Type(Integer32):
    """Custom type cLPolicyQosProfile based on Integer32"""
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
        *(("none", 1),
          ("silver", 2),
          ("gold", 3),
          ("platinum", 4),
          ("bronze", 5))
    )


_CLPolicyQosProfile_Type.__name__ = "Integer32"
_CLPolicyQosProfile_Object = MibTableColumn
cLPolicyQosProfile = _CLPolicyQosProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 1, 1, 7),
    _CLPolicyQosProfile_Type()
)
cLPolicyQosProfile.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyQosProfile.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyQosProfile.setDescription("This object specifies the QoS to be applied on client.")
_CLPolicySessionTimeout_Type = Unsigned32
_CLPolicySessionTimeout_Object = MibTableColumn
cLPolicySessionTimeout = _CLPolicySessionTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 1, 1, 8),
    _CLPolicySessionTimeout_Type()
)
cLPolicySessionTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicySessionTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicySessionTimeout.setDescription("This object specifies the session timeout to be applied on client.")
_CLPolicySleepTimeout_Type = Unsigned32
_CLPolicySleepTimeout_Object = MibTableColumn
cLPolicySleepTimeout = _CLPolicySleepTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 1, 1, 9),
    _CLPolicySleepTimeout_Type()
)
cLPolicySleepTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicySleepTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicySleepTimeout.setDescription("This object specifies the sleep timeout to be applied on client.")
_CLPolicyRowStatus_Type = RowStatus
_CLPolicyRowStatus_Object = MibTableColumn
cLPolicyRowStatus = _CLPolicyRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 1, 1, 10),
    _CLPolicyRowStatus_Type()
)
cLPolicyRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyRowStatus.setDescription("This object specifies the Row Status for creation/deletion of a particular policy entry in the table.")
_CLPolicyFlexAclName_Type = SnmpAdminString
_CLPolicyFlexAclName_Object = MibTableColumn
cLPolicyFlexAclName = _CLPolicyFlexAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 1, 1, 11),
    _CLPolicyFlexAclName_Type()
)
cLPolicyFlexAclName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyFlexAclName.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyFlexAclName.setDescription("This object specifies the FlexConnect ACL to be applied on client using a Policy. This will be effective only on locally switched WLANs.")
_CLPolicyAvcProfileName_Type = SnmpAdminString
_CLPolicyAvcProfileName_Object = MibTableColumn
cLPolicyAvcProfileName = _CLPolicyAvcProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 1, 1, 12),
    _CLPolicyAvcProfileName_Type()
)
cLPolicyAvcProfileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyAvcProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyAvcProfileName.setDescription("This object specifies the avc profilename to be applied on client.")
_CLPolicyMdnsProfileName_Type = SnmpAdminString
_CLPolicyMdnsProfileName_Object = MibTableColumn
cLPolicyMdnsProfileName = _CLPolicyMdnsProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 1, 1, 13),
    _CLPolicyMdnsProfileName_Type()
)
cLPolicyMdnsProfileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyMdnsProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyMdnsProfileName.setDescription("This object specifies the MDNS profile name to be applied on client.")
_CLPolicyFlexVlanId_Type = Unsigned32
_CLPolicyFlexVlanId_Object = MibTableColumn
cLPolicyFlexVlanId = _CLPolicyFlexVlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 1, 1, 14),
    _CLPolicyFlexVlanId_Type()
)
cLPolicyFlexVlanId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyFlexVlanId.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyFlexVlanId.setDescription("This object specifies the flex VLAN to be applied on client .")
_CLPolicyUrlAclName_Type = SnmpAdminString
_CLPolicyUrlAclName_Object = MibTableColumn
cLPolicyUrlAclName = _CLPolicyUrlAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 1, 1, 15),
    _CLPolicyUrlAclName_Type()
)
cLPolicyUrlAclName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyUrlAclName.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyUrlAclName.setDescription("This object specifies the URL ACL to be applied on client .")
_CLPolicyOpendnsProfileName_Type = SnmpAdminString
_CLPolicyOpendnsProfileName_Object = MibTableColumn
cLPolicyOpendnsProfileName = _CLPolicyOpendnsProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 1, 1, 16),
    _CLPolicyOpendnsProfileName_Type()
)
cLPolicyOpendnsProfileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyOpendnsProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyOpendnsProfileName.setDescription("This object specifies the opendns profile name to be applied on client .")
_CLPolicyDeviceTable_Object = MibTable
cLPolicyDeviceTable = _CLPolicyDeviceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 2)
)
if mibBuilder.loadTexts:
    cLPolicyDeviceTable.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyDeviceTable.setDescription("A table for the device types to be added in each native Profiling Policy on the controller. Rows are added or deleted by explicit management actions initiated by the user from a network management station through the cLPolicyDeviceRowStatus object.")
_CLPolicyDeviceEntry_Object = MibTableRow
cLPolicyDeviceEntry = _CLPolicyDeviceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 2, 1)
)
cLPolicyDeviceEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLPolicyIndex"),
    (0, "CISCO-LWAPP-WLAN-MIB", "cLPolicyDeviceIndex"),
)
if mibBuilder.loadTexts:
    cLPolicyDeviceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyDeviceEntry.setDescription("An entry in cLPolicyConfigTable.")
_CLPolicyDeviceIndex_Type = Unsigned32
_CLPolicyDeviceIndex_Object = MibTableColumn
cLPolicyDeviceIndex = _CLPolicyDeviceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 2, 1, 1),
    _CLPolicyDeviceIndex_Type()
)
cLPolicyDeviceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLPolicyDeviceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyDeviceIndex.setDescription("This object indicates the index of the device type configured on the policy.")
_CLPolicyDeviceName_Type = SnmpAdminString
_CLPolicyDeviceName_Object = MibTableColumn
cLPolicyDeviceName = _CLPolicyDeviceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 2, 1, 2),
    _CLPolicyDeviceName_Type()
)
cLPolicyDeviceName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyDeviceName.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyDeviceName.setDescription("This object specifies name of the device configured on the policy.")
_CLPolicyDeviceRowStatus_Type = RowStatus
_CLPolicyDeviceRowStatus_Object = MibTableColumn
cLPolicyDeviceRowStatus = _CLPolicyDeviceRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 2, 1, 3),
    _CLPolicyDeviceRowStatus_Type()
)
cLPolicyDeviceRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyDeviceRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyDeviceRowStatus.setDescription("This object specifies the Row Status for creation/deletion of a particular device entry in the table.")
_CLPolicyActiveHoursTable_Object = MibTable
cLPolicyActiveHoursTable = _CLPolicyActiveHoursTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 3)
)
if mibBuilder.loadTexts:
    cLPolicyActiveHoursTable.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyActiveHoursTable.setDescription("A table for the active hours to be added in each native Profiling Policy on the controller. Rows are added or deleted by explicit management actions initiated by the user from a network management station through the cLPolicyActiveHoursRowStatus object.")
_CLPolicyActiveHoursEntry_Object = MibTableRow
cLPolicyActiveHoursEntry = _CLPolicyActiveHoursEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 3, 1)
)
cLPolicyActiveHoursEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLPolicyIndex"),
    (0, "CISCO-LWAPP-WLAN-MIB", "cLPolicyActiveDay"),
)
if mibBuilder.loadTexts:
    cLPolicyActiveHoursEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyActiveHoursEntry.setDescription("An entry in cLPolicyActiveHoursTable.")


class _CLPolicyActiveDay_Type(Integer32):
    """Custom type cLPolicyActiveDay based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("mon", 1),
          ("tue", 2),
          ("wed", 3),
          ("thu", 4),
          ("fri", 5),
          ("sat", 6),
          ("sun", 7))
    )


_CLPolicyActiveDay_Type.__name__ = "Integer32"
_CLPolicyActiveDay_Object = MibTableColumn
cLPolicyActiveDay = _CLPolicyActiveDay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 3, 1, 1),
    _CLPolicyActiveDay_Type()
)
cLPolicyActiveDay.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLPolicyActiveDay.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyActiveDay.setDescription("This object specifies the Index of the day for which active hours is configured on the policy.")
_CLPolicyActiveStartTime_Type = TimeTicks
_CLPolicyActiveStartTime_Object = MibTableColumn
cLPolicyActiveStartTime = _CLPolicyActiveStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 3, 1, 2),
    _CLPolicyActiveStartTime_Type()
)
cLPolicyActiveStartTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyActiveStartTime.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyActiveStartTime.setDescription("This object specifies a start of active hours for a day added to a Policy.")
_CLPolicyActiveEndTime_Type = TimeTicks
_CLPolicyActiveEndTime_Object = MibTableColumn
cLPolicyActiveEndTime = _CLPolicyActiveEndTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 3, 1, 3),
    _CLPolicyActiveEndTime_Type()
)
cLPolicyActiveEndTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyActiveEndTime.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyActiveEndTime.setDescription("This object specifies a end of active hours for a day added to a Policy.")
_CLPolicyActiveHoursRowStatus_Type = RowStatus
_CLPolicyActiveHoursRowStatus_Object = MibTableColumn
cLPolicyActiveHoursRowStatus = _CLPolicyActiveHoursRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 3, 1, 4),
    _CLPolicyActiveHoursRowStatus_Type()
)
cLPolicyActiveHoursRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyActiveHoursRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyActiveHoursRowStatus.setDescription("This object specifies the Row Status for creation/deletion of a particular entry in the table.")
_CLPolicyWlanSchedulingTable_Object = MibTable
cLPolicyWlanSchedulingTable = _CLPolicyWlanSchedulingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 4)
)
if mibBuilder.loadTexts:
    cLPolicyWlanSchedulingTable.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyWlanSchedulingTable.setDescription("This table represents the WLAN scheduling on the controller. Rows are added or deleted by explicit management actions initiated by the user from a network management station through the cLPolicyWlanSchedulingRowStatus object.")
_CLPolicyWlanSchedulingEntry_Object = MibTableRow
cLPolicyWlanSchedulingEntry = _CLPolicyWlanSchedulingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 4, 1)
)
cLPolicyWlanSchedulingEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLPolicyIndex"),
    (0, "CISCO-LWAPP-WLAN-MIB", "cLPolicyWlanSchedulingDay"),
)
if mibBuilder.loadTexts:
    cLPolicyWlanSchedulingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyWlanSchedulingEntry.setDescription("Each entry in this table represents the configuration attributes of cLPolicyWlanSchedulingTable.")


class _CLPolicyWlanSchedulingDay_Type(Integer32):
    """Custom type cLPolicyWlanSchedulingDay based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("mon", 1),
          ("tue", 2),
          ("wed", 3),
          ("thu", 4),
          ("fri", 5),
          ("sat", 6),
          ("sun", 7))
    )


_CLPolicyWlanSchedulingDay_Type.__name__ = "Integer32"
_CLPolicyWlanSchedulingDay_Object = MibTableColumn
cLPolicyWlanSchedulingDay = _CLPolicyWlanSchedulingDay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 4, 1, 1),
    _CLPolicyWlanSchedulingDay_Type()
)
cLPolicyWlanSchedulingDay.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLPolicyWlanSchedulingDay.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyWlanSchedulingDay.setDescription("This object specifies the day for which WLAN scheduling is configured on the policy.")
_CLPolicyWlanSchedulingStatus_Type = TruthValue
_CLPolicyWlanSchedulingStatus_Object = MibTableColumn
cLPolicyWlanSchedulingStatus = _CLPolicyWlanSchedulingStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 4, 1, 2),
    _CLPolicyWlanSchedulingStatus_Type()
)
cLPolicyWlanSchedulingStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyWlanSchedulingStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyWlanSchedulingStatus.setDescription("This object specifies scheduling status per WLAN. A value of 'true' indicates that scheduling status is enabled on a WLAN. A value of 'false' indicates that scheduling status is disabled on a WLAN.")
_CLPolicyWlanSchedulingStartTime_Type = TimeTicks
_CLPolicyWlanSchedulingStartTime_Object = MibTableColumn
cLPolicyWlanSchedulingStartTime = _CLPolicyWlanSchedulingStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 4, 1, 3),
    _CLPolicyWlanSchedulingStartTime_Type()
)
cLPolicyWlanSchedulingStartTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyWlanSchedulingStartTime.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyWlanSchedulingStartTime.setDescription("This object specifies a start of WLAN scheduling hours for a day added to a Policy.")
_CLPolicyWlanSchedulingEndTime_Type = TimeTicks
_CLPolicyWlanSchedulingEndTime_Object = MibTableColumn
cLPolicyWlanSchedulingEndTime = _CLPolicyWlanSchedulingEndTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 4, 1, 4),
    _CLPolicyWlanSchedulingEndTime_Type()
)
cLPolicyWlanSchedulingEndTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyWlanSchedulingEndTime.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyWlanSchedulingEndTime.setDescription("This object specifies a end of WLAN scheduling hours for a day added to a Policy.")
_CLPolicyWlanSchedulingRowStatus_Type = RowStatus
_CLPolicyWlanSchedulingRowStatus_Object = MibTableColumn
cLPolicyWlanSchedulingRowStatus = _CLPolicyWlanSchedulingRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 7, 4, 1, 5),
    _CLPolicyWlanSchedulingRowStatus_Type()
)
cLPolicyWlanSchedulingRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyWlanSchedulingRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyWlanSchedulingRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_CiscoLwappAPGroupsHyperlocationConfig_ObjectIdentity = ObjectIdentity
ciscoLwappAPGroupsHyperlocationConfig = _CiscoLwappAPGroupsHyperlocationConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 8)
)
_CLAPGroupsHyperlocationConfigTable_Object = MibTable
cLAPGroupsHyperlocationConfigTable = _CLAPGroupsHyperlocationConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 8, 1)
)
if mibBuilder.loadTexts:
    cLAPGroupsHyperlocationConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsHyperlocationConfigTable.setDescription("A table for configuring Hyperlocation settings allowed for each AP Group. Each site can have a set of HALO and PakRSSI parameters associated with it.")
_CLAPGroupsHyperlocationConfigEntry_Object = MibTableRow
cLAPGroupsHyperlocationConfigEntry = _CLAPGroupsHyperlocationConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 8, 1, 1)
)
cLAPGroupsHyperlocationConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLAPGroupName"),
)
if mibBuilder.loadTexts:
    cLAPGroupsHyperlocationConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsHyperlocationConfigEntry.setDescription("An entry in cLAPGroupsHyperlocationConfigEntry. cLAPGroupName is mandatory for creating an entry in CLAPGroupsHyperlocationConfigEntry .")


class _CLAPGroupsHyperlocationEnable_Type(TruthValue):
    """Custom type cLAPGroupsHyperlocationEnable based on TruthValue"""
    defaultValue = 2


_CLAPGroupsHyperlocationEnable_Type.__name__ = "TruthValue"
_CLAPGroupsHyperlocationEnable_Object = MibTableColumn
cLAPGroupsHyperlocationEnable = _CLAPGroupsHyperlocationEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 8, 1, 1, 1),
    _CLAPGroupsHyperlocationEnable_Type()
)
cLAPGroupsHyperlocationEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLAPGroupsHyperlocationEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsHyperlocationEnable.setDescription("This object represents the state of Hyperlocation. A value of 'true' indicates that Hyperlocation is enabled. A value of 'false' indicates that Hyperlocation is disabled.")


class _CLAPGroupsPakRssiThreshold_Type(Integer32):
    """Custom type cLAPGroupsPakRssiThreshold based on Integer32"""
    defaultValue = -100


_CLAPGroupsPakRssiThreshold_Type.__name__ = "Integer32"
_CLAPGroupsPakRssiThreshold_Object = MibTableColumn
cLAPGroupsPakRssiThreshold = _CLAPGroupsPakRssiThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 8, 1, 1, 2),
    _CLAPGroupsPakRssiThreshold_Type()
)
cLAPGroupsPakRssiThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLAPGroupsPakRssiThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsPakRssiThreshold.setDescription("This object represents the threshold value for Packet RSSI location feature. Valid range is -100 dbm to -50 dbm.")


class _CLAPGroupsPakRssiThresholdTrigger_Type(Gauge32):
    """Custom type cLAPGroupsPakRssiThresholdTrigger based on Gauge32"""
    defaultValue = 10

    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CLAPGroupsPakRssiThresholdTrigger_Type.__name__ = "Gauge32"
_CLAPGroupsPakRssiThresholdTrigger_Object = MibTableColumn
cLAPGroupsPakRssiThresholdTrigger = _CLAPGroupsPakRssiThresholdTrigger_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 8, 1, 1, 3),
    _CLAPGroupsPakRssiThresholdTrigger_Type()
)
cLAPGroupsPakRssiThresholdTrigger.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLAPGroupsPakRssiThresholdTrigger.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsPakRssiThresholdTrigger.setUnits("dbm")
if mibBuilder.loadTexts:
    cLAPGroupsPakRssiThresholdTrigger.setDescription("This object represents the trigger threshold value for Packet RSSI location feature. Valid range is 1 dbm to 100 dbm.")
_CLAPGroupsPakRssiNtpIpAddressType_Type = InetAddressType
_CLAPGroupsPakRssiNtpIpAddressType_Object = MibTableColumn
cLAPGroupsPakRssiNtpIpAddressType = _CLAPGroupsPakRssiNtpIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 8, 1, 1, 4),
    _CLAPGroupsPakRssiNtpIpAddressType_Type()
)
cLAPGroupsPakRssiNtpIpAddressType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLAPGroupsPakRssiNtpIpAddressType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cLAPGroupsPakRssiNtpIpAddressType.setDescription("This object represents the NTP server IP address type for Packet RSSI location feature.")
_CLAPGroupsPakRssiNtpAddress_Type = InetAddress
_CLAPGroupsPakRssiNtpAddress_Object = MibTableColumn
cLAPGroupsPakRssiNtpAddress = _CLAPGroupsPakRssiNtpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 8, 1, 1, 5),
    _CLAPGroupsPakRssiNtpAddress_Type()
)
cLAPGroupsPakRssiNtpAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLAPGroupsPakRssiNtpAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    cLAPGroupsPakRssiNtpAddress.setDescription("This object represents the NTP server IP address for Packet RSSI location feature.")
_CiscoLwappAPGroupsPortConfig_ObjectIdentity = ObjectIdentity
ciscoLwappAPGroupsPortConfig = _CiscoLwappAPGroupsPortConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 9)
)
_CLAPGroupsPortConfigTable_Object = MibTable
cLAPGroupsPortConfigTable = _CLAPGroupsPortConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 9, 1)
)
if mibBuilder.loadTexts:
    cLAPGroupsPortConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsPortConfigTable.setDescription("A table for configuring port settings allowed for each AP Group.")
_CLAPGroupsPortConfigEntry_Object = MibTableRow
cLAPGroupsPortConfigEntry = _CLAPGroupsPortConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 9, 1, 1)
)
cLAPGroupsPortConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLAPGroupName"),
    (0, "CISCO-LWAPP-WLAN-MIB", "cLAPGroupsLANPortNumber"),
)
if mibBuilder.loadTexts:
    cLAPGroupsPortConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsPortConfigEntry.setDescription("An entry in cLAPGroupsPortConfigEntry. cLAPGroupName is mandatory for creating a entry in CLAPGroupsPortConfigEntry .")
_CLAPGroupsLANPortNumber_Type = Unsigned32
_CLAPGroupsLANPortNumber_Object = MibTableColumn
cLAPGroupsLANPortNumber = _CLAPGroupsLANPortNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 9, 1, 1, 1),
    _CLAPGroupsLANPortNumber_Type()
)
cLAPGroupsLANPortNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLAPGroupsLANPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsLANPortNumber.setDescription("This object uniquely identifies the LAN port number of an AP Group. Each AP Group can have up to 3 LAN ports.")


class _CLAPGroupsLANPortStatus_Type(Integer32):
    """Custom type cLAPGroupsLANPortStatus based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 0),
          ("enabled", 1))
    )


_CLAPGroupsLANPortStatus_Type.__name__ = "Integer32"
_CLAPGroupsLANPortStatus_Object = MibTableColumn
cLAPGroupsLANPortStatus = _CLAPGroupsLANPortStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 9, 1, 1, 2),
    _CLAPGroupsLANPortStatus_Type()
)
cLAPGroupsLANPortStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupsLANPortStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsLANPortStatus.setDescription("This object represents the LAN port state. A value of 'true' indicates that selected LAN Port is enabled. A value of 'false' indicates that LAN Port is disabled.")


class _CLAPGroupsLANPortPoeStatus_Type(Integer32):
    """Custom type cLAPGroupsLANPortPoeStatus based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("notsupported", 0),
          ("disabled", 1),
          ("enabled", 2))
    )


_CLAPGroupsLANPortPoeStatus_Type.__name__ = "Integer32"
_CLAPGroupsLANPortPoeStatus_Object = MibTableColumn
cLAPGroupsLANPortPoeStatus = _CLAPGroupsLANPortPoeStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 9, 1, 1, 3),
    _CLAPGroupsLANPortPoeStatus_Type()
)
cLAPGroupsLANPortPoeStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupsLANPortPoeStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsLANPortPoeStatus.setDescription("This object represents the LAN port POE state. A value of 'true' indicates that POE is enabled. A value of 'false' indicates that POE is disabled.")


class _CLAPGroupsLANPortRlanName_Type(SnmpAdminString):
    """Custom type cLAPGroupsLANPortRlanName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CLAPGroupsLANPortRlanName_Type.__name__ = "SnmpAdminString"
_CLAPGroupsLANPortRlanName_Object = MibTableColumn
cLAPGroupsLANPortRlanName = _CLAPGroupsLANPortRlanName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 9, 1, 1, 4),
    _CLAPGroupsLANPortRlanName_Type()
)
cLAPGroupsLANPortRlanName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupsLANPortRlanName.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsLANPortRlanName.setDescription("This object represents the remote LAN name of the corresponding port.")
_CLAPGroupsLANPortRowStatus_Type = RowStatus
_CLAPGroupsLANPortRowStatus_Object = MibTableColumn
cLAPGroupsLANPortRowStatus = _CLAPGroupsLANPortRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 9, 1, 1, 5),
    _CLAPGroupsLANPortRowStatus_Type()
)
cLAPGroupsLANPortRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupsLANPortRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsLANPortRowStatus.setDescription("This is the status column for this row and used to create and delete specific instances of rows in this table. cLAPGroupName and cLAPGroupsLANPortNumber are mandatory for creating and deleting an entry.")
_CLAPGroupsExtModuleConfigTable_Object = MibTable
cLAPGroupsExtModuleConfigTable = _CLAPGroupsExtModuleConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 9, 2)
)
if mibBuilder.loadTexts:
    cLAPGroupsExtModuleConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsExtModuleConfigTable.setDescription("A table for configuring external module settings allowed for each AP Group. An entry in this table is created for each AP group.")
_CLAPGroupsExtModuleConfigEntry_Object = MibTableRow
cLAPGroupsExtModuleConfigEntry = _CLAPGroupsExtModuleConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 9, 2, 1)
)
cLAPGroupsExtModuleConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLAPGroupName"),
)
if mibBuilder.loadTexts:
    cLAPGroupsExtModuleConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsExtModuleConfigEntry.setDescription("An entry in cLAPGroupsExtModuleConfigEntry. cLAPGroupName is mandatory for creating an entry in CLAPGroupsExtModuleConfigEntry .")


class _CLAPGroupsExtModuleStatus_Type(Integer32):
    """Custom type cLAPGroupsExtModuleStatus based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 0),
          ("enabled", 1))
    )


_CLAPGroupsExtModuleStatus_Type.__name__ = "Integer32"
_CLAPGroupsExtModuleStatus_Object = MibTableColumn
cLAPGroupsExtModuleStatus = _CLAPGroupsExtModuleStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 9, 2, 1, 1),
    _CLAPGroupsExtModuleStatus_Type()
)
cLAPGroupsExtModuleStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLAPGroupsExtModuleStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsExtModuleStatus.setDescription("This object represents the external module state. A value of 'true' indicates that external module is enabled. A value of 'false' indicates that external module is disabled.")


class _CLAPGroupsExtModuleRlanName_Type(SnmpAdminString):
    """Custom type cLAPGroupsExtModuleRlanName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CLAPGroupsExtModuleRlanName_Type.__name__ = "SnmpAdminString"
_CLAPGroupsExtModuleRlanName_Object = MibTableColumn
cLAPGroupsExtModuleRlanName = _CLAPGroupsExtModuleRlanName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 9, 2, 1, 2),
    _CLAPGroupsExtModuleRlanName_Type()
)
cLAPGroupsExtModuleRlanName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLAPGroupsExtModuleRlanName.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsExtModuleRlanName.setDescription("This object represents the remote lan name of the external module.")
_CiscoLwappAPGroupNtpConfig_ObjectIdentity = ObjectIdentity
ciscoLwappAPGroupNtpConfig = _CiscoLwappAPGroupNtpConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10)
)
_CLwappAPGroupNtpConfigTable_Object = MibTable
cLwappAPGroupNtpConfigTable = _CLwappAPGroupNtpConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 1)
)
if mibBuilder.loadTexts:
    cLwappAPGroupNtpConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLwappAPGroupNtpConfigTable.setDescription("This table represents the NTP-server configuration for AP-Group. The creation of a new row in cLwappAPGroupNtpConfigTable, through an explicit network management action, results in creation of an entry in this table. Similarly, deletion of a row in cLwappAPGroupNtpConfigTable through user action causes the deletion of corresponding rows in this table.")
_CLAPGroupNtpConfigEntry_Object = MibTableRow
cLAPGroupNtpConfigEntry = _CLAPGroupNtpConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 1, 1)
)
cLAPGroupNtpConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLAPGroupNtpIndex"),
)
if mibBuilder.loadTexts:
    cLAPGroupNtpConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNtpConfigEntry.setDescription("Each entry in this table represents AP-Group NTP server info. A maximum of 32 entries can be added.")
_CLAPGroupNtpIndex_Type = Unsigned32
_CLAPGroupNtpIndex_Object = MibTableColumn
cLAPGroupNtpIndex = _CLAPGroupNtpIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 1, 1, 1),
    _CLAPGroupNtpIndex_Type()
)
cLAPGroupNtpIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLAPGroupNtpIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNtpIndex.setDescription("This object specifies the index value at which NTP server is to be created.")
_CLAPGroupNtpAddressType_Type = InetAddressType
_CLAPGroupNtpAddressType_Object = MibTableColumn
cLAPGroupNtpAddressType = _CLAPGroupNtpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 1, 1, 2),
    _CLAPGroupNtpAddressType_Type()
)
cLAPGroupNtpAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupNtpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNtpAddressType.setDescription("This object specifies the IP address type (IPv4 or IPv6) of the NTP Server")
_CLAPGroupNtpAddress_Type = InetAddress
_CLAPGroupNtpAddress_Object = MibTableColumn
cLAPGroupNtpAddress = _CLAPGroupNtpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 1, 1, 3),
    _CLAPGroupNtpAddress_Type()
)
cLAPGroupNtpAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupNtpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNtpAddress.setDescription("This object specifies the IP address of the NTP Server")


class _CLAPGroupNtpAuthKeyIndex_Type(Unsigned32):
    """Custom type cLAPGroupNtpAuthKeyIndex based on Unsigned32"""
    defaultValue = 0


_CLAPGroupNtpAuthKeyIndex_Type.__name__ = "Unsigned32"
_CLAPGroupNtpAuthKeyIndex_Object = MibTableColumn
cLAPGroupNtpAuthKeyIndex = _CLAPGroupNtpAuthKeyIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 1, 1, 4),
    _CLAPGroupNtpAuthKeyIndex_Type()
)
cLAPGroupNtpAuthKeyIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupNtpAuthKeyIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNtpAuthKeyIndex.setDescription("This object specifies key-index for NTP server authentication.")


class _CLAPGroupNtpAuthEnable_Type(TruthValue):
    """Custom type cLAPGroupNtpAuthEnable based on TruthValue"""
    defaultValue = 2


_CLAPGroupNtpAuthEnable_Type.__name__ = "TruthValue"
_CLAPGroupNtpAuthEnable_Object = MibTableColumn
cLAPGroupNtpAuthEnable = _CLAPGroupNtpAuthEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 1, 1, 5),
    _CLAPGroupNtpAuthEnable_Type()
)
cLAPGroupNtpAuthEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupNtpAuthEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNtpAuthEnable.setDescription("This object specifies authentication for NTP server - A value of 'true' indicates authentication is enabled. - A value of 'false' indicates authentication is disabled.")
_CLAPGroupNtpRowStatus_Type = RowStatus
_CLAPGroupNtpRowStatus_Object = MibTableColumn
cLAPGroupNtpRowStatus = _CLAPGroupNtpRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 1, 1, 6),
    _CLAPGroupNtpRowStatus_Type()
)
cLAPGroupNtpRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupNtpRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNtpRowStatus.setDescription("This object specifies row-status for creation/deletion of NTP server entry.")
_CLAPGroupNtpAuthKeyConfigTable_Object = MibTable
cLAPGroupNtpAuthKeyConfigTable = _CLAPGroupNtpAuthKeyConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 2)
)
if mibBuilder.loadTexts:
    cLAPGroupNtpAuthKeyConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNtpAuthKeyConfigTable.setDescription("The table represents configuration for authentication-key list to be used with AP-Group NTP server list. The creation of a new row in cLAPGroupNtpAuthKeyConfigTable, through an explicit network management action, results in creation of an entry in this table. Similarly, deletion of a row in cLAPGroupNtpAuthKeyConfigTable through user action causes the deletion of corresponding rows in this table.")
_CLAPGroupNtpAuthKeyConfigEntry_Object = MibTableRow
cLAPGroupNtpAuthKeyConfigEntry = _CLAPGroupNtpAuthKeyConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 2, 1)
)
cLAPGroupNtpAuthKeyConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLAPGroupNtpAuthKeyListIndex"),
)
if mibBuilder.loadTexts:
    cLAPGroupNtpAuthKeyConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNtpAuthKeyConfigEntry.setDescription("Each entry in this table represents AP-Group NTP authentication key parameter. A total of 32 entries can be added.")
_CLAPGroupNtpAuthKeyListIndex_Type = Unsigned32
_CLAPGroupNtpAuthKeyListIndex_Object = MibTableColumn
cLAPGroupNtpAuthKeyListIndex = _CLAPGroupNtpAuthKeyListIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 2, 1, 1),
    _CLAPGroupNtpAuthKeyListIndex_Type()
)
cLAPGroupNtpAuthKeyListIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLAPGroupNtpAuthKeyListIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNtpAuthKeyListIndex.setDescription("This object specifies the index of the auth-key.")


class _CLAPGroupNtpAuthKeyFormat_Type(Integer32):
    """Custom type cLAPGroupNtpAuthKeyFormat based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ascii", 1),
          ("hex", 2))
    )


_CLAPGroupNtpAuthKeyFormat_Type.__name__ = "Integer32"
_CLAPGroupNtpAuthKeyFormat_Object = MibTableColumn
cLAPGroupNtpAuthKeyFormat = _CLAPGroupNtpAuthKeyFormat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 2, 1, 2),
    _CLAPGroupNtpAuthKeyFormat_Type()
)
cLAPGroupNtpAuthKeyFormat.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupNtpAuthKeyFormat.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNtpAuthKeyFormat.setDescription("This object specifies whether the auth-key is ascii or hex")
_CLAPGroupNtpAuthKeyString_Type = OctetString
_CLAPGroupNtpAuthKeyString_Object = MibTableColumn
cLAPGroupNtpAuthKeyString = _CLAPGroupNtpAuthKeyString_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 2, 1, 3),
    _CLAPGroupNtpAuthKeyString_Type()
)
cLAPGroupNtpAuthKeyString.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupNtpAuthKeyString.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNtpAuthKeyString.setDescription("This object specifies the value of auth-key string")


class _CLAPGroupNtpAuthKeyType_Type(Integer32):
    """Custom type cLAPGroupNtpAuthKeyType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("md5", 1),
          ("sha1", 2))
    )


_CLAPGroupNtpAuthKeyType_Type.__name__ = "Integer32"
_CLAPGroupNtpAuthKeyType_Object = MibTableColumn
cLAPGroupNtpAuthKeyType = _CLAPGroupNtpAuthKeyType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 2, 1, 4),
    _CLAPGroupNtpAuthKeyType_Type()
)
cLAPGroupNtpAuthKeyType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupNtpAuthKeyType.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNtpAuthKeyType.setDescription("This object specifies whether the auth-key is md5 or sha1")
_CLAPGroupNtpAuthKeyRowStatus_Type = RowStatus
_CLAPGroupNtpAuthKeyRowStatus_Object = MibTableColumn
cLAPGroupNtpAuthKeyRowStatus = _CLAPGroupNtpAuthKeyRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 2, 1, 5),
    _CLAPGroupNtpAuthKeyRowStatus_Type()
)
cLAPGroupNtpAuthKeyRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupNtpAuthKeyRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNtpAuthKeyRowStatus.setDescription("This object specifies row-status for creation/deletion for AP-Group auth-key entry.")
_CLAPGroupNtpServerConfigTable_Object = MibTable
cLAPGroupNtpServerConfigTable = _CLAPGroupNtpServerConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 3)
)
if mibBuilder.loadTexts:
    cLAPGroupNtpServerConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNtpServerConfigTable.setDescription("This table represents configuration of NTP-server for each AP Group.")
_CLAPGroupNtpServerConfigEntry_Object = MibTableRow
cLAPGroupNtpServerConfigEntry = _CLAPGroupNtpServerConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 3, 1)
)
cLAPGroupNtpServerConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLAPGroupName"),
    (0, "CISCO-LWAPP-WLAN-MIB", "cLAPGroupNtpServerIndex"),
)
if mibBuilder.loadTexts:
    cLAPGroupNtpServerConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNtpServerConfigEntry.setDescription("Each entry in this table represents NTP server used by AP-Group.")
_CLAPGroupNtpServerIndex_Type = Unsigned32
_CLAPGroupNtpServerIndex_Object = MibTableColumn
cLAPGroupNtpServerIndex = _CLAPGroupNtpServerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 3, 1, 1),
    _CLAPGroupNtpServerIndex_Type()
)
cLAPGroupNtpServerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLAPGroupNtpServerIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNtpServerIndex.setDescription("This object specifies the NTP server index to be used for AP-Group.")


class _CLAPGroupNtpServerAuthEnable_Type(TruthValue):
    """Custom type cLAPGroupNtpServerAuthEnable based on TruthValue"""
    defaultValue = 2


_CLAPGroupNtpServerAuthEnable_Type.__name__ = "TruthValue"
_CLAPGroupNtpServerAuthEnable_Object = MibTableColumn
cLAPGroupNtpServerAuthEnable = _CLAPGroupNtpServerAuthEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 3, 1, 2),
    _CLAPGroupNtpServerAuthEnable_Type()
)
cLAPGroupNtpServerAuthEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLAPGroupNtpServerAuthEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNtpServerAuthEnable.setDescription("This object specifies authentication for NTP for AP-Group - A value of 'true' indicates authentication is enabled. - A value of 'false' indicates authentication is disabled.")
_CLAPGroupNtpServerRowStatus_Type = RowStatus
_CLAPGroupNtpServerRowStatus_Object = MibTableColumn
cLAPGroupNtpServerRowStatus = _CLAPGroupNtpServerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 3, 1, 3),
    _CLAPGroupNtpServerRowStatus_Type()
)
cLAPGroupNtpServerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupNtpServerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupNtpServerRowStatus.setDescription("This object specifies row-status for creation/deletion for NTP AP-Group entry.")
_CLAPGroupGlobalNtpServerConfigTable_Object = MibTable
cLAPGroupGlobalNtpServerConfigTable = _CLAPGroupGlobalNtpServerConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 4)
)
if mibBuilder.loadTexts:
    cLAPGroupGlobalNtpServerConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupGlobalNtpServerConfigTable.setDescription("The table represents NTP-server configuration to be used as global AP Group.")
_CLAPGroupGlobalNtpServerConfigEntry_Object = MibTableRow
cLAPGroupGlobalNtpServerConfigEntry = _CLAPGroupGlobalNtpServerConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 4, 1)
)
cLAPGroupGlobalNtpServerConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLAPGroupGlobalNtpServerIndex"),
)
if mibBuilder.loadTexts:
    cLAPGroupGlobalNtpServerConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupGlobalNtpServerConfigEntry.setDescription("Each entry in this table represents AP-Group NTP Server to be used for global configuration.")
_CLAPGroupGlobalNtpServerIndex_Type = Unsigned32
_CLAPGroupGlobalNtpServerIndex_Object = MibTableColumn
cLAPGroupGlobalNtpServerIndex = _CLAPGroupGlobalNtpServerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 4, 1, 1),
    _CLAPGroupGlobalNtpServerIndex_Type()
)
cLAPGroupGlobalNtpServerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLAPGroupGlobalNtpServerIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupGlobalNtpServerIndex.setDescription("This object specifies NTP server index to be mapped as global AP-Group NTP server.")


class _CLAPGroupGlobalNtpServerAuth_Type(TruthValue):
    """Custom type cLAPGroupGlobalNtpServerAuth based on TruthValue"""
    defaultValue = 2


_CLAPGroupGlobalNtpServerAuth_Type.__name__ = "TruthValue"
_CLAPGroupGlobalNtpServerAuth_Object = MibTableColumn
cLAPGroupGlobalNtpServerAuth = _CLAPGroupGlobalNtpServerAuth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 4, 1, 2),
    _CLAPGroupGlobalNtpServerAuth_Type()
)
cLAPGroupGlobalNtpServerAuth.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupGlobalNtpServerAuth.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupGlobalNtpServerAuth.setDescription("This object specifies authentication for global AP-Group NTP server - A value of 'true' indicates authentication is enabled. - A value of 'false' indicates authentication is disabled.")
_CLAPGroupGlobalNtpServerRowStatus_Type = RowStatus
_CLAPGroupGlobalNtpServerRowStatus_Object = MibTableColumn
cLAPGroupGlobalNtpServerRowStatus = _CLAPGroupGlobalNtpServerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 1, 10, 4, 1, 3),
    _CLAPGroupGlobalNtpServerRowStatus_Type()
)
cLAPGroupGlobalNtpServerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAPGroupGlobalNtpServerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupGlobalNtpServerRowStatus.setDescription("This object specifies row-status for creation/deletion for global NTP AP-Group entry.")
_CiscoLwappWlanMIBConform_ObjectIdentity = ObjectIdentity
ciscoLwappWlanMIBConform = _CiscoLwappWlanMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2)
)
_CiscoLwappWlanMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoLwappWlanMIBCompliances = _CiscoLwappWlanMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 1)
)
_CiscoLwappWlanMIBGroups_ObjectIdentity = ObjectIdentity
ciscoLwappWlanMIBGroups = _CiscoLwappWlanMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2)
)

# Managed Objects groups

ciscoLwappWlanConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 1)
)
ciscoLwappWlanConfigGroup.setObjects(
    ("CISCO-LWAPP-WLAN-MIB", "cLWlanRowStatus")
)
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigGroup.setDescription("This collection of objects represent the configuration of WLANs on the controller to be passed to an LWAPP AP. ciscoLwappWlanConfigGroup object is superseded by ciscoLwappWlanConfigGroupSup1.")

ciscoLwappWlanConfigGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 2)
)
ciscoLwappWlanConfigGroupSup1.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLWlanRowStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanProfileName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanSsid"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanDiagChan"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanStorageType"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigGroupSup1.setDescription("This collection of objects represent the configuration of WLANs on the controller to be passed to an LWAPP AP.")

ciscoLwappWlanConfigClientGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 3)
)
ciscoLwappWlanConfigClientGroup.setObjects(
    ("CISCO-LWAPP-WLAN-MIB", "cLWlanClientAclName")
)
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigClientGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigClientGroup.setDescription("This collection of objects represent the configuration of WLANs on the controller to be passed to an 8021.11 clients.")

ciscoLwappWlan11uConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 4)
)
ciscoLwappWlan11uConfigGroup.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLWlan11uStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uInternetAccess"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uNetworkType"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uVenueGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uVenueType"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uVenueName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uOui"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uOuiIsBeacon"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uOuiRowStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uOuiStorageType"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlan11uConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoLwappWlan11uConfigGroup.setDescription("This collection of objects represents 802.11u related configuration of WLANs on the controller to be passed to an AP. ciscoLwappWlan11uConfigGroup object is superseded by ciscoLwappWlan11uConfigGroupsup1.")

ciscoLwappAPGroupsVlanConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 5)
)
ciscoLwappAPGroupsVlanConfigGroup.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsVlanMappingInterfaceName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupNACSupport"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsVlanConfigRowStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsVlanConfigStorageType"))
)
if mibBuilder.loadTexts:
    ciscoLwappAPGroupsVlanConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoLwappAPGroupsVlanConfigGroup.setDescription("This collection of objects represent the configuration of AP Groups Vlan on the controller to be passed to an AP. ciscoLwappAPGroupsVlanConfigGroup object is superseded by ciscoLwappAPGroupsVlanConfigGroupSup2.")

ciscoLwappWlanConfigGroupSup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 6)
)
ciscoLwappWlanConfigGroupSup2.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLWlanLoadBalancingEnable"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanBandSelectEnable"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanPassiveClientEnable"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanIsWired"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanIngressInterface"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanNACSupport"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanWepKeyChange"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanChdEnable"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan802dot11anDTIM"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan802dot11bgnDTIM"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigGroupSup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigGroupSup2.setDescription("This collection of objects represent the configuration of WLANs on the controller to be passed to an LWAPP AP.")

ciscoLwappWlanConfigClientGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 7)
)
ciscoLwappWlanConfigClientGroupSup1.setObjects(
    ("CISCO-LWAPP-WLAN-MIB", "cLWlanP2PBlocking")
)
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigClientGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigClientGroupSup1.setDescription("This collection of objects represent the configuration of WLANs on the controller to be passed to an 8021.11 clients.")

ciscoLwappWlanConfigGroupSup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 8)
)
ciscoLwappWlanConfigGroupSup3.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLWlanReAnchorRoamedVoiceClientsEnable"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanMulticastInterfaceEnable"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanMulticastInterface"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanMulticastDirectEnable"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanNACPostureSupport"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanMaxClientsAccepted"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanScanDeferPriority"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanScanDeferTime"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanLanSubType"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanWebAuthOnMacFilterFailureEnabled"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanStaticIpTunnelingEnabled"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanEapProfileName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanSetEapProfileName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanMaxClientsAllowedPerAP"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanMdnsMode"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanOpportunisticKeyCaching"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigGroupSup3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigGroupSup3.setDescription("This collection of objects represent the configuration of WLANs on the controller to be passed to an LWAPP AP.")

ciscoLwappWlan11uConfigGroupsup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 9)
)
ciscoLwappWlan11uConfigGroupsup1.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLWlan11uStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uInternetAccess"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uNetworkType"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uHessid"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uNetworkAuthType"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uOui"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uOuiIsBeacon"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uOuiRowStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uOuiStorageType"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uRealmName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uRealmRowStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uRealmEapMethod"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uRealmEapRowStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uRealmEapAuthMethod"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uRealmEapAuthParam"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uRealmEapAuthRowStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uDomainName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uDomainRowStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11u3gppCountryCode"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11u3gppNetworkCode"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11u3gppRowStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uIpAddressAvailIpv4"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uIpAddressAvailIpv6"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlan11uConfigGroupsup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlan11uConfigGroupsup1.setDescription("This collection of objects represents 802.11u related configuration of WLANs on the controller to be passed to an AP.")

ciscoLwappWlanServiceAdvertisementConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 10)
)
ciscoLwappWlanServiceAdvertisementConfigGroup.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLWlanServiceAdvertisementStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanServiceAdvertisementMsapServerIndex"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanServiceAdvertisementConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlanServiceAdvertisementConfigGroup.setDescription("This collection of objects represents 802.11u related configuration of WLANs on the controller to be passed to an AP.")

ciscoLwappWlanHotSpot2ConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 11)
)
ciscoLwappWlanHotSpot2ConfigGroup.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLWlanHotSpot2OperatorName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanHotSpot2OperatorLanguage"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanHotSpot2OperatorRowStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanHotSpot2PortConfigIpProtocol"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanHotSpot2PortConfigPortNumber"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanHotSpot2PortConfigStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanHotSpot2PortConfigRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanHotSpot2ConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlanHotSpot2ConfigGroup.setDescription("This collection of objects represents 802.11u related configuration of WLANs on the controller to be passed to an AP.")

ciscoLwappWlanIosConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 12)
)
ciscoLwappWlanIosConfigGroup.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLWlanIosAccountingMethodListName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanIosAuthenticationMethodListName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanIosMacFilteringMethodListName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanIosWebAuthMethodListName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanIosQosUpStreamProfileName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanIosQosDownStreamProfileName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanIngressDHCPOption82Format"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanIngressDHCPOption82Ascii"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanIngressDHCPOption82Rid"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanIngressDHCPOption82Enable"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanIosScanDeferPriority"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanIosWebAuthParameterMapName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanIosQosClientUpStreamProfileName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanIosQosClientDownStreamProfileName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanIosAuthorizationMethodListName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanIosWebAuthAuthorizationMethodListName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanIosMacOverrideMethodListName"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanIosConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlanIosConfigGroup.setDescription("This collection of objects represents IOS related configuration of WLANs on the controller to be passed to an AP.")

ciscoLwappWlanQosConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 13)
)
ciscoLwappWlanQosConfigGroup.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLWlanClientDSAverageDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanClientUSAverageDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanClientDSBurstDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanClientUSBurstDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanClientDSAvgRealTimeDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanClientUSAvgRealTimeDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanClientDSBurstRealTimeDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanClientUSBurstRealTimeDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanSsidDSAverageDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanSsidUSAverageDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanSsidDSBurstDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanSsidUSBurstDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanSsidDSAvgRealTimeDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanSsidUSAvgRealTimeDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanSsidDSBurstRealTimeDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanSsidUSBurstRealTimeDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanWlanDSAverageDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanWlanUSAverageDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanWlanDSBurstDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanWlanUSBurstDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanWlanDSAvgRealTimeDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanWlanUSAvgRealTimeDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanWlanDSBurstRealTimeDataRate"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanWlanUSBurstRealTimeDataRate"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanQosConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlanQosConfigGroup.setDescription("This collection of objects represents QoS related configuration of WLANs on the controller to be passed to an AP.")

ciscoLwappWlanConfigGroupSup4 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 14)
)
ciscoLwappWlanConfigGroupSup4.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLWlanKtsCacSupportEnabled"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanWifiDirectPolicyStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanWebAuthIPv6AclName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanHotSpot2Enabled"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanMaxClientsAllowedPerRadio"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanDhcpDeviceProfiling"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanMacAuthOverDot1xEnabled"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanUserTimeout"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanUserIdleThreshold"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanHttpDeviceProfiling"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanHotSpotClearConfig"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanRadiusAuthFourthServer"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanRadiusAuthFifthServer"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanRadiusAuthSixthServer"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanRadiusAcctFourthServer"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanRadiusAcctFifthServer"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanRadiusAcctSixthServer"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanSelfAnchorEnabled"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigGroupSup4.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigGroupSup4.setDescription("This collection of objects represent the configuration of WLANs on the controller to be passed to an LWAPP AP.This object is superceded by ciscoLwappWlanConfigGroupSup5. ciscoLwappWlanConfigGroupSup4 object is superseded by ciscoLwappWlanConfigGroupSup5.")

ciscoLwappWlan11uConfigGroupsup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 15)
)
ciscoLwappWlan11uConfigGroupsup2.setObjects(
    ("CISCO-LWAPP-WLAN-MIB", "cLWlan11uRealmEapAuthCredentialType")
)
if mibBuilder.loadTexts:
    ciscoLwappWlan11uConfigGroupsup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlan11uConfigGroupsup2.setDescription("This collection of objects represents 802.11u related configuration of WLANs on the controller to be passed to an AP.")

ciscoLwappWlanHotSpot2ConfigGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 16)
)
ciscoLwappWlanHotSpot2ConfigGroupSup1.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLWlanHotSpot2WanLinkStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanHotSpot2WanSymLinkStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanHotSpot2WanDownLinkSpeed"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanHotSpot2WanUpLinkSpeed"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanHotSpot2ConfigGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlanHotSpot2ConfigGroupSup1.setDescription("This collection of objects represents 802.11u related configuration of WLANs on the controller to be passed to an AP.")

ciscoLwappAPGroupsVlanConfigGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 17)
)
ciscoLwappAPGroupsVlanConfigGroupSup1.setObjects(
    ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsWlanOrderIndex")
)
if mibBuilder.loadTexts:
    ciscoLwappAPGroupsVlanConfigGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappAPGroupsVlanConfigGroupSup1.setDescription("This collection of objects represent the configuration of AP Groups Vlan on the controller to be passed to an AP.")

cLAPGroupsVenueConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 18)
)
cLAPGroupsVenueConfigGroup.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsVenueConfigVenueGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsVenueConfigVenueType"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsVenueConfigVenueName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsVenueConfigLanguage"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsOperatingClass"))
)
if mibBuilder.loadTexts:
    cLAPGroupsVenueConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsVenueConfigGroup.setDescription("This collection of objects represent the configuration of Venue groups on the controller to be passed to an AP.")

cLAPGroupsMultipleVenueGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 19)
)
cLAPGroupsMultipleVenueGroup.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsMultipleVenueName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsMultipleVenueRowStatus"))
)
if mibBuilder.loadTexts:
    cLAPGroupsMultipleVenueGroup.setStatus("current")
if mibBuilder.loadTexts:
    cLAPGroupsMultipleVenueGroup.setDescription("This collection of objects represent the configuration of Venue groups on the controller to be passed to an AP.")

ciscoLwappWlanConfigClientGroupSup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 20)
)
ciscoLwappWlanConfigClientGroupSup2.setObjects(
    ("CISCO-LWAPP-WLAN-MIB", "cLWlanClientIPv6AclName")
)
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigClientGroupSup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigClientGroupSup2.setDescription("This collection of objects represent the configuration of WLANs on the controller to be passed to an 8021.11 clients.")

ciscoLwappWlanConfigFlexibleNetflowGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 21)
)
ciscoLwappWlanConfigFlexibleNetflowGroup.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLWlanFlexibleNetflowMonitorName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanFlexibleNetflowRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigFlexibleNetflowGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigFlexibleNetflowGroup.setDescription("This collection of objects represent the configuration of flexible netflow policy details per WLAN on the conroller to be passed to an AP.")

ciscoLwappWlanConfigGroupSup5 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 22)
)
ciscoLwappWlanConfigGroupSup5.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLWlanKtsCacSupportEnabled"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanWifiDirectPolicyStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanWebAuthIPv6AclName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanHotSpot2Enabled"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanMaxClientsAllowedPerRadio"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanDhcpDeviceProfiling"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanMacAuthOverDot1xEnabled"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanUserTimeout"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanUserIdleThreshold"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanHttpDeviceProfiling"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanHotSpotClearConfig"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanRadiusAuthFourthServer"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanRadiusAuthFifthServer"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanRadiusAuthSixthServer"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanRadiusAcctFourthServer"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanRadiusAcctFifthServer"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanRadiusAcctSixthServer"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanSelfAnchorEnabled"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlanUniversalAdmin"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigGroupSup5.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigGroupSup5.setDescription("This collection of objects represent the configuration of WLANs on the controller to be passed to an LWAPP AP.")

ciscoLwappAPGroupsVlanConfigGroupSup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 23)
)
ciscoLwappAPGroupsVlanConfigGroupSup2.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLAPGroupNACSupport"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsVlanConfigRowStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsVlanConfigStorageType"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsVlanMappingInterfaceNameRev1"))
)
if mibBuilder.loadTexts:
    ciscoLwappAPGroupsVlanConfigGroupSup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappAPGroupsVlanConfigGroupSup2.setDescription("This collection of objects represent the configuration of AP Groups Vlan on the controller to be passed to an AP.")

ciscoLwappWlanConfigGroupSup6 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 24)
)
ciscoLwappWlanConfigGroupSup6.setObjects(
    ("CISCO-LWAPP-WLAN-MIB", "cLWlan11acMuMimoEnabled")
)
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigGroupSup6.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigGroupSup6.setDescription("This collection of objects represent the configuration of WLANs on the controller to be passed to an LWAPP AP.")

ciscoLwappWlanConfigGroupSup7 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 25)
)
ciscoLwappWlanConfigGroupSup7.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsHyperlocationEnable"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsPakRssiThreshold"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsPakRssiThresholdTrigger"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsPakRssiNtpIpAddressType"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsPakRssiNtpAddress"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigGroupSup7.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigGroupSup7.setDescription("This collection of objects represent the configuration of AP Groups HyperLocation on the controller to be passed to an LWAPP AP.")

ciscoLwappWlanConfigGroupSup8 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 26)
)
ciscoLwappWlanConfigGroupSup8.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsLANPortStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsLANPortPoeStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsLANPortRlanName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsLANPortRowStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsExtModuleStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsExtModuleRlanName"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigGroupSup8.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlanConfigGroupSup8.setDescription("This collection of objects represent the configuration of AP Groups LAN Port on the controller to be passed to an LWAPP AP.")

ciscoLwappWlan11vConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 27)
)
ciscoLwappWlan11vConfigGroup.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLWlan11vBssTransEnable"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11vDisassocImmiEnable"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11vDisassocTimer"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11vOpRoamDisassocTimer"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11vDMSEnable"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlan11vConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlan11vConfigGroup.setDescription("This collection of objects represents 802.11v BSS Transistion related configuration of WLANs on the controller to be passed to an AP.")

ciscoLwappApGroupConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 28)
)
ciscoLwappApGroupConfigGroup.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLAPGroupNasId"),
        ("CISCO-LWAPP-WLAN-MIB", "cLApGroupPreferMode"),
        ("CISCO-LWAPP-WLAN-MIB", "cLApGroupGlobalWebAuthConfig"),
        ("CISCO-LWAPP-WLAN-MIB", "cLApGroupExternalWebAuthUrl"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsPolicyIndex"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsPolicyWlanProfile"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsPolicyRowStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupTrafficQinqEnabled"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupDhcpQinqEnabled"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupQinqServiceVlanId"))
)
if mibBuilder.loadTexts:
    ciscoLwappApGroupConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappApGroupConfigGroup.setDescription("This collection of objects represents AP group related configuration of WLANs on the controller.")

ciscoLwappPolicyConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 29)
)
ciscoLwappPolicyConfigGroup.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLPolicyName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicyRoleName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicyEapType"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicyAclName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicyVlanId"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicyQosProfile"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicySessionTimeout"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicySleepTimeout"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicyRowStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicyFlexAclName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicyAvcProfileName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicyMdnsProfileName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicyFlexVlanId"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicyUrlAclName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicyOpendnsProfileName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicyDeviceName"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicyDeviceRowStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicyActiveStartTime"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicyActiveEndTime"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicyActiveHoursRowStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicyWlanSchedulingStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicyWlanSchedulingStartTime"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicyWlanSchedulingEndTime"),
        ("CISCO-LWAPP-WLAN-MIB", "cLPolicyWlanSchedulingRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoLwappPolicyConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappPolicyConfigGroup.setDescription("This collection of objects represents Policy related configuration of WLANs on the controller.")

ciscoLwappWlan11kConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 30)
)
ciscoLwappWlan11kConfigGroup.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLWlan11kAssistedRoamingEnable"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11kNeighborListEnable"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11kDualbandNeigListEnable"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlan11kConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlan11kConfigGroup.setDescription("This collection of objects represent the configuration of AP Groups 11k on the controller to be passed to an LWAPP AP.")

ciscoLwappWlan11axConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 31)
)
ciscoLwappWlan11axConfigGroup.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLWlan11axMuMimoUplinkEnable"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11axMuMimoDownlinkEnable"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11axOfdmaUplinkEnable"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11axOfdmaDownlinkEnable"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11axTargetWaketimeEnable"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11axBssColorModeEnable"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11axBssColorCode"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11axBssPartialColorEnable"),
        ("CISCO-LWAPP-WLAN-MIB", "cLWlan11axTwtBroadcastSupport"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlan11axConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappWlan11axConfigGroup.setDescription("This collection of objects represents 802.11ax related configuration of WLANs on the controller to be passed to an AP.")

ciscoLwappApGroupNtpServerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 2, 32)
)
ciscoLwappApGroupNtpServerGroup.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "cLAPGroupNtpIndex"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupNtpAddress"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupNtpAddressType"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupNtpAuthKeyIndex"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupNtpAuthEnable"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupNtpRowStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupNtpAuthKeyFormat"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupNtpAuthKeyListIndex"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupNtpAuthKeyString"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupNtpAuthKeyType"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupNtpAuthKeyRowStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupGlobalNtpServerAuth"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupGlobalNtpServerRowStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupGlobalNtpServerIndex"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupNtpServerAuthEnable"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupNtpServerRowStatus"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupNtpServerIndex"))
)
if mibBuilder.loadTexts:
    ciscoLwappApGroupNtpServerGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappApGroupNtpServerGroup.setDescription("This collection of objects represents NTP related configuration for AP-Group on the controller.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoLwappWlanMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 1, 1)
)
ciscoLwappWlanMIBCompliance.setObjects(
    ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroup")
)
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappWlanMIB module.")

ciscoLwappWlanMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 1, 2)
)
ciscoLwappWlanMIBComplianceRev1.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroup"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev1.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappWlanMIB module.")

ciscoLwappWlanMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 1, 3)
)
ciscoLwappWlanMIBComplianceRev2.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11uConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappAPGroupsVlanConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroupSup1"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev2.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappWlanMIB module.")

ciscoLwappWlanMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 1, 4)
)
ciscoLwappWlanMIBComplianceRev3.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11uConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappAPGroupsVlanConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup3"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev3.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappWlanMIB module.")

ciscoLwappWlanMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 1, 5)
)
ciscoLwappWlanMIBComplianceRev4.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappAPGroupsVlanConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup3"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11uConfigGroupsup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanServiceAdvertisementConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanHotSpot2ConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanIosConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanQosConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11uConfigGroupsup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup4"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanHotSpot2ConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappAPGroupsVlanConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsVenueConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsMultipleVenueGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroupSup2"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev4.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappWlanMIB module.")

ciscoLwappWlanMIBComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 1, 6)
)
ciscoLwappWlanMIBComplianceRev5.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappAPGroupsVlanConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup3"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11uConfigGroupsup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanServiceAdvertisementConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanHotSpot2ConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanIosConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanQosConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11uConfigGroupsup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup4"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanHotSpot2ConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappAPGroupsVlanConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsVenueConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsMultipleVenueGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigFlexibleNetflowGroup"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev5.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappWlanMIB module.")

ciscoLwappWlanMIBComplianceRev6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 1, 7)
)
ciscoLwappWlanMIBComplianceRev6.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup3"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11uConfigGroupsup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanServiceAdvertisementConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanHotSpot2ConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanIosConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanQosConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11uConfigGroupsup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup4"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanHotSpot2ConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappAPGroupsVlanConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsVenueConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsMultipleVenueGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigFlexibleNetflowGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappAPGroupsVlanConfigGroupSup2"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev6.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev6.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappWlanMIB module.")

ciscoLwappWlanMIBComplianceRev7 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 1, 8)
)
ciscoLwappWlanMIBComplianceRev7.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup3"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11uConfigGroupsup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanServiceAdvertisementConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanHotSpot2ConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanIosConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanQosConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11uConfigGroupsup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup4"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanHotSpot2ConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappAPGroupsVlanConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsVenueConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsMultipleVenueGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigFlexibleNetflowGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappAPGroupsVlanConfigGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup6"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev7.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev7.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappWlanMIB module.")

ciscoLwappWlanMIBComplianceRev8 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 1, 9)
)
ciscoLwappWlanMIBComplianceRev8.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup3"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11uConfigGroupsup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanServiceAdvertisementConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanHotSpot2ConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanIosConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanQosConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11uConfigGroupsup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup4"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanHotSpot2ConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappAPGroupsVlanConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsVenueConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsMultipleVenueGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigFlexibleNetflowGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappAPGroupsVlanConfigGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup6"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup7"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup8"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev8.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev8.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappWlanMIB module.")

ciscoLwappWlanMIBComplianceRev9 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 1, 10)
)
ciscoLwappWlanMIBComplianceRev9.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup3"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11uConfigGroupsup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanServiceAdvertisementConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanHotSpot2ConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanIosConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanQosConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11uConfigGroupsup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanHotSpot2ConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappAPGroupsVlanConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsVenueConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsMultipleVenueGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigFlexibleNetflowGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup5"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappAPGroupsVlanConfigGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup6"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup7"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup8"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11vConfigGroup"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev9.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev9.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappWlanMIB module.")

ciscoLwappWlanMIBComplianceRev10 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 1, 11)
)
ciscoLwappWlanMIBComplianceRev10.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup3"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11uConfigGroupsup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanServiceAdvertisementConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanHotSpot2ConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanIosConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanQosConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11uConfigGroupsup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanHotSpot2ConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappAPGroupsVlanConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsVenueConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsMultipleVenueGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigFlexibleNetflowGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup5"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappAPGroupsVlanConfigGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup6"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup7"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup8"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11vConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappApGroupConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappPolicyConfigGroup"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev10.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev10.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappWlanMIB module.")

ciscoLwappWlanMIBComplianceRev11 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 1, 12)
)
ciscoLwappWlanMIBComplianceRev11.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup3"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11uConfigGroupsup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanServiceAdvertisementConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanHotSpot2ConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanIosConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanQosConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11uConfigGroupsup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanHotSpot2ConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappAPGroupsVlanConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsVenueConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsMultipleVenueGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigFlexibleNetflowGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup5"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappAPGroupsVlanConfigGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup6"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup7"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup8"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11vConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappApGroupConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappPolicyConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11kConfigGroup"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev11.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev11.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappWlanMIB module.")

ciscoLwappWlanMIBComplianceRev12 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 512, 2, 1, 13)
)
ciscoLwappWlanMIBComplianceRev12.setObjects(
      *(("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup3"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11uConfigGroupsup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanServiceAdvertisementConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanHotSpot2ConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanIosConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanQosConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11uConfigGroupsup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanHotSpot2ConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappAPGroupsVlanConfigGroupSup1"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsVenueConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "cLAPGroupsMultipleVenueGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigClientGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigFlexibleNetflowGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup5"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappAPGroupsVlanConfigGroupSup2"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup6"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup7"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlanConfigGroupSup8"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11vConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappApGroupConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappPolicyConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11kConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappWlan11axConfigGroup"),
        ("CISCO-LWAPP-WLAN-MIB", "ciscoLwappApGroupNtpServerGroup"))
)
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev12.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappWlanMIBComplianceRev12.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappWlanMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LWAPP-WLAN-MIB",
    **{"ciscoLwappWlanMIB": ciscoLwappWlanMIB,
       "ciscoLwappWlanMIBNotifs": ciscoLwappWlanMIBNotifs,
       "ciscoLwappWlanMIBObjects": ciscoLwappWlanMIBObjects,
       "ciscoLwappWlanConfig": ciscoLwappWlanConfig,
       "cLWlanConfigTable": cLWlanConfigTable,
       "cLWlanConfigEntry": cLWlanConfigEntry,
       "cLWlanIndex": cLWlanIndex,
       "cLWlanRowStatus": cLWlanRowStatus,
       "cLWlanProfileName": cLWlanProfileName,
       "cLWlanSsid": cLWlanSsid,
       "cLWlanDiagChan": cLWlanDiagChan,
       "cLWlanStorageType": cLWlanStorageType,
       "cLWlanIsWired": cLWlanIsWired,
       "cLWlanIngressInterface": cLWlanIngressInterface,
       "cLWlanNACSupport": cLWlanNACSupport,
       "cLWlanWepKeyChange": cLWlanWepKeyChange,
       "cLWlanChdEnable": cLWlanChdEnable,
       "cLWlan802dot11anDTIM": cLWlan802dot11anDTIM,
       "cLWlan802dot11bgnDTIM": cLWlan802dot11bgnDTIM,
       "cLWlanLoadBalancingEnable": cLWlanLoadBalancingEnable,
       "cLWlanBandSelectEnable": cLWlanBandSelectEnable,
       "cLWlanPassiveClientEnable": cLWlanPassiveClientEnable,
       "cLWlanReAnchorRoamedVoiceClientsEnable": cLWlanReAnchorRoamedVoiceClientsEnable,
       "cLWlanMulticastInterfaceEnable": cLWlanMulticastInterfaceEnable,
       "cLWlanMulticastInterface": cLWlanMulticastInterface,
       "cLWlanMulticastDirectEnable": cLWlanMulticastDirectEnable,
       "cLWlanNACPostureSupport": cLWlanNACPostureSupport,
       "cLWlanMaxClientsAccepted": cLWlanMaxClientsAccepted,
       "cLWlanScanDeferPriority": cLWlanScanDeferPriority,
       "cLWlanScanDeferTime": cLWlanScanDeferTime,
       "cLWlanLanSubType": cLWlanLanSubType,
       "cLWlanWebAuthOnMacFilterFailureEnabled": cLWlanWebAuthOnMacFilterFailureEnabled,
       "cLWlanStaticIpTunnelingEnabled": cLWlanStaticIpTunnelingEnabled,
       "cLWlanKtsCacSupportEnabled": cLWlanKtsCacSupportEnabled,
       "cLWlanWifiDirectPolicyStatus": cLWlanWifiDirectPolicyStatus,
       "cLWlanWebAuthIPv6AclName": cLWlanWebAuthIPv6AclName,
       "cLWlanHotSpot2Enabled": cLWlanHotSpot2Enabled,
       "cLWlanMaxClientsAllowedPerRadio": cLWlanMaxClientsAllowedPerRadio,
       "cLWlanDhcpDeviceProfiling": cLWlanDhcpDeviceProfiling,
       "cLWlanMacAuthOverDot1xEnabled": cLWlanMacAuthOverDot1xEnabled,
       "cLWlanUserTimeout": cLWlanUserTimeout,
       "cLWlanUserIdleThreshold": cLWlanUserIdleThreshold,
       "cLWlanHttpDeviceProfiling": cLWlanHttpDeviceProfiling,
       "cLWlanHotSpotClearConfig": cLWlanHotSpotClearConfig,
       "cLWlanRadiusAuthFourthServer": cLWlanRadiusAuthFourthServer,
       "cLWlanRadiusAuthFifthServer": cLWlanRadiusAuthFifthServer,
       "cLWlanRadiusAuthSixthServer": cLWlanRadiusAuthSixthServer,
       "cLWlanRadiusAcctFourthServer": cLWlanRadiusAcctFourthServer,
       "cLWlanRadiusAcctFifthServer": cLWlanRadiusAcctFifthServer,
       "cLWlanRadiusAcctSixthServer": cLWlanRadiusAcctSixthServer,
       "cLWlanSelfAnchorEnabled": cLWlanSelfAnchorEnabled,
       "cLWlanUniversalAdmin": cLWlanUniversalAdmin,
       "cLWlan11acMuMimoEnabled": cLWlan11acMuMimoEnabled,
       "cLWlan11vDisassocImmiEnable": cLWlan11vDisassocImmiEnable,
       "cLWlan11vDisassocTimer": cLWlan11vDisassocTimer,
       "cLWlan11vOpRoamDisassocTimer": cLWlan11vOpRoamDisassocTimer,
       "cLWlan11kAssistedRoamingEnable": cLWlan11kAssistedRoamingEnable,
       "cLWlan11kNeighborListEnable": cLWlan11kNeighborListEnable,
       "cLWlan11kDualbandNeigListEnable": cLWlan11kDualbandNeigListEnable,
       "cLWlan11vDMSEnable": cLWlan11vDMSEnable,
       "cLWlan11vBssTransEnable": cLWlan11vBssTransEnable,
       "cLWlanEapProfileName": cLWlanEapProfileName,
       "cLWlanSetEapProfileName": cLWlanSetEapProfileName,
       "cLWlanMaxClientsAllowedPerAP": cLWlanMaxClientsAllowedPerAP,
       "cLWlanMdnsMode": cLWlanMdnsMode,
       "cLWlanOpportunisticKeyCaching": cLWlanOpportunisticKeyCaching,
       "cLWlanConfigClientTable": cLWlanConfigClientTable,
       "cLWlanConfigClientEntry": cLWlanConfigClientEntry,
       "cLWlanClientAclName": cLWlanClientAclName,
       "cLWlanP2PBlocking": cLWlanP2PBlocking,
       "cLWlanClientIPv6AclName": cLWlanClientIPv6AclName,
       "cLWlanConfigQosTable": cLWlanConfigQosTable,
       "cLWlanConfigQosEntry": cLWlanConfigQosEntry,
       "cLWlanClientDSAverageDataRate": cLWlanClientDSAverageDataRate,
       "cLWlanClientUSAverageDataRate": cLWlanClientUSAverageDataRate,
       "cLWlanClientDSBurstDataRate": cLWlanClientDSBurstDataRate,
       "cLWlanClientUSBurstDataRate": cLWlanClientUSBurstDataRate,
       "cLWlanClientDSAvgRealTimeDataRate": cLWlanClientDSAvgRealTimeDataRate,
       "cLWlanClientUSAvgRealTimeDataRate": cLWlanClientUSAvgRealTimeDataRate,
       "cLWlanClientDSBurstRealTimeDataRate": cLWlanClientDSBurstRealTimeDataRate,
       "cLWlanClientUSBurstRealTimeDataRate": cLWlanClientUSBurstRealTimeDataRate,
       "cLWlanSsidDSAverageDataRate": cLWlanSsidDSAverageDataRate,
       "cLWlanSsidUSAverageDataRate": cLWlanSsidUSAverageDataRate,
       "cLWlanSsidDSBurstDataRate": cLWlanSsidDSBurstDataRate,
       "cLWlanSsidUSBurstDataRate": cLWlanSsidUSBurstDataRate,
       "cLWlanSsidDSAvgRealTimeDataRate": cLWlanSsidDSAvgRealTimeDataRate,
       "cLWlanSsidUSAvgRealTimeDataRate": cLWlanSsidUSAvgRealTimeDataRate,
       "cLWlanSsidDSBurstRealTimeDataRate": cLWlanSsidDSBurstRealTimeDataRate,
       "cLWlanSsidUSBurstRealTimeDataRate": cLWlanSsidUSBurstRealTimeDataRate,
       "cLWlanWlanDSAverageDataRate": cLWlanWlanDSAverageDataRate,
       "cLWlanWlanUSAverageDataRate": cLWlanWlanUSAverageDataRate,
       "cLWlanWlanDSBurstDataRate": cLWlanWlanDSBurstDataRate,
       "cLWlanWlanUSBurstDataRate": cLWlanWlanUSBurstDataRate,
       "cLWlanWlanDSAvgRealTimeDataRate": cLWlanWlanDSAvgRealTimeDataRate,
       "cLWlanWlanUSAvgRealTimeDataRate": cLWlanWlanUSAvgRealTimeDataRate,
       "cLWlanWlanDSBurstRealTimeDataRate": cLWlanWlanDSBurstRealTimeDataRate,
       "cLWlanWlanUSBurstRealTimeDataRate": cLWlanWlanUSBurstRealTimeDataRate,
       "cLWlanConfigIosTable": cLWlanConfigIosTable,
       "cLWlanConfigIosEntry": cLWlanConfigIosEntry,
       "cLWlanIosAccountingMethodListName": cLWlanIosAccountingMethodListName,
       "cLWlanIosAuthenticationMethodListName": cLWlanIosAuthenticationMethodListName,
       "cLWlanIosMacFilteringMethodListName": cLWlanIosMacFilteringMethodListName,
       "cLWlanIosWebAuthMethodListName": cLWlanIosWebAuthMethodListName,
       "cLWlanIosQosUpStreamProfileName": cLWlanIosQosUpStreamProfileName,
       "cLWlanIosQosDownStreamProfileName": cLWlanIosQosDownStreamProfileName,
       "cLWlanIngressDHCPOption82Format": cLWlanIngressDHCPOption82Format,
       "cLWlanIngressDHCPOption82Ascii": cLWlanIngressDHCPOption82Ascii,
       "cLWlanIngressDHCPOption82Rid": cLWlanIngressDHCPOption82Rid,
       "cLWlanIngressDHCPOption82Enable": cLWlanIngressDHCPOption82Enable,
       "cLWlanIosScanDeferPriority": cLWlanIosScanDeferPriority,
       "cLWlanIosWebAuthParameterMapName": cLWlanIosWebAuthParameterMapName,
       "cLWlanIosQosClientUpStreamProfileName": cLWlanIosQosClientUpStreamProfileName,
       "cLWlanIosQosClientDownStreamProfileName": cLWlanIosQosClientDownStreamProfileName,
       "cLWlanIosAuthorizationMethodListName": cLWlanIosAuthorizationMethodListName,
       "cLWlanIosWebAuthAuthorizationMethodListName": cLWlanIosWebAuthAuthorizationMethodListName,
       "cLWlanIosMacOverrideMethodListName": cLWlanIosMacOverrideMethodListName,
       "cLWlanFlexibleNetflowTable": cLWlanFlexibleNetflowTable,
       "cLWlanFlexibleNetflowEntry": cLWlanFlexibleNetflowEntry,
       "cLWlanFlexibleNetflowPolicyTypeIndex": cLWlanFlexibleNetflowPolicyTypeIndex,
       "cLWlanFlexibleNetflowMonitorName": cLWlanFlexibleNetflowMonitorName,
       "cLWlanFlexibleNetflowRowStatus": cLWlanFlexibleNetflowRowStatus,
       "cLWlan11axConfigTable": cLWlan11axConfigTable,
       "cLWlan11axConfigEntry": cLWlan11axConfigEntry,
       "cLWlan11axMuMimoUplinkEnable": cLWlan11axMuMimoUplinkEnable,
       "cLWlan11axMuMimoDownlinkEnable": cLWlan11axMuMimoDownlinkEnable,
       "cLWlan11axOfdmaUplinkEnable": cLWlan11axOfdmaUplinkEnable,
       "cLWlan11axOfdmaDownlinkEnable": cLWlan11axOfdmaDownlinkEnable,
       "cLWlan11axTargetWaketimeEnable": cLWlan11axTargetWaketimeEnable,
       "cLWlan11axBssColorModeEnable": cLWlan11axBssColorModeEnable,
       "cLWlan11axBssColorCode": cLWlan11axBssColorCode,
       "cLWlan11axBssPartialColorEnable": cLWlan11axBssPartialColorEnable,
       "cLWlan11axTwtBroadcastSupport": cLWlan11axTwtBroadcastSupport,
       "ciscoLwappAPGroupsVlanConfig": ciscoLwappAPGroupsVlanConfig,
       "cLAPGroupsVlanConfigTable": cLAPGroupsVlanConfigTable,
       "cLAPGroupsVlanConfigEntry": cLAPGroupsVlanConfigEntry,
       "cLAPGroupName": cLAPGroupName,
       "cLAPGroupsVlanMappingInterfaceName": cLAPGroupsVlanMappingInterfaceName,
       "cLAPGroupNACSupport": cLAPGroupNACSupport,
       "cLAPGroupsVlanConfigRowStatus": cLAPGroupsVlanConfigRowStatus,
       "cLAPGroupsVlanConfigStorageType": cLAPGroupsVlanConfigStorageType,
       "cLAPGroupsWlanOrderIndex": cLAPGroupsWlanOrderIndex,
       "cLAPGroupsVlanMappingInterfaceNameRev1": cLAPGroupsVlanMappingInterfaceNameRev1,
       "cLAPGroupsVenueConfigTable": cLAPGroupsVenueConfigTable,
       "cLAPGroupsVenueConfigEntry": cLAPGroupsVenueConfigEntry,
       "cLAPGroupsVenueConfigVenueGroup": cLAPGroupsVenueConfigVenueGroup,
       "cLAPGroupsVenueConfigVenueType": cLAPGroupsVenueConfigVenueType,
       "cLAPGroupsVenueConfigVenueName": cLAPGroupsVenueConfigVenueName,
       "cLAPGroupsVenueConfigLanguage": cLAPGroupsVenueConfigLanguage,
       "cLAPGroupsOperatingClass": cLAPGroupsOperatingClass,
       "cLAPGroupsMultipleVenueTable": cLAPGroupsMultipleVenueTable,
       "cLAPGroupsMultipleVenueEntry": cLAPGroupsMultipleVenueEntry,
       "cLAPGroupsMultipleVenueLanguage": cLAPGroupsMultipleVenueLanguage,
       "cLAPGroupsMultipleVenueName": cLAPGroupsMultipleVenueName,
       "cLAPGroupsMultipleVenueRowStatus": cLAPGroupsMultipleVenueRowStatus,
       "cLAPGroupsPolicyTable": cLAPGroupsPolicyTable,
       "cLAPGroupsPolicyEntry": cLAPGroupsPolicyEntry,
       "cLAPGroupsPolicyWlanId": cLAPGroupsPolicyWlanId,
       "cLAPGroupsPolicyPriIndex": cLAPGroupsPolicyPriIndex,
       "cLAPGroupsPolicyIndex": cLAPGroupsPolicyIndex,
       "cLAPGroupsPolicyWlanProfile": cLAPGroupsPolicyWlanProfile,
       "cLAPGroupsPolicyRowStatus": cLAPGroupsPolicyRowStatus,
       "cLAPGroupQinqConfigTable": cLAPGroupQinqConfigTable,
       "cLAPGroupQinqConfigEntry": cLAPGroupQinqConfigEntry,
       "cLAPGroupTrafficQinqEnabled": cLAPGroupTrafficQinqEnabled,
       "cLAPGroupDhcpQinqEnabled": cLAPGroupDhcpQinqEnabled,
       "cLAPGroupQinqServiceVlanId": cLAPGroupQinqServiceVlanId,
       "cLAPGroupConfigTable": cLAPGroupConfigTable,
       "cLAPGroupConfigEntry": cLAPGroupConfigEntry,
       "cLApGroupPreferMode": cLApGroupPreferMode,
       "cLApGroupGlobalWebAuthConfig": cLApGroupGlobalWebAuthConfig,
       "cLApGroupExternalWebAuthUrl": cLApGroupExternalWebAuthUrl,
       "ciscoLwappWlan11uConfig": ciscoLwappWlan11uConfig,
       "cLWlan11uTable": cLWlan11uTable,
       "cLWlan11uEntry": cLWlan11uEntry,
       "cLWlan11uStatus": cLWlan11uStatus,
       "cLWlan11uInternetAccess": cLWlan11uInternetAccess,
       "cLWlan11uNetworkType": cLWlan11uNetworkType,
       "cLWlan11uVenueGroup": cLWlan11uVenueGroup,
       "cLWlan11uVenueType": cLWlan11uVenueType,
       "cLWlan11uVenueName": cLWlan11uVenueName,
       "cLWlan11uHessid": cLWlan11uHessid,
       "cLWlan11uNetworkAuthType": cLWlan11uNetworkAuthType,
       "cLWlan11uIpAddressAvailIpv4": cLWlan11uIpAddressAvailIpv4,
       "cLWlan11uIpAddressAvailIpv6": cLWlan11uIpAddressAvailIpv6,
       "cLWlan11uOuiTable": cLWlan11uOuiTable,
       "cLWlan11uOuiEntry": cLWlan11uOuiEntry,
       "cLWlan11uOuiIndex": cLWlan11uOuiIndex,
       "cLWlan11uOui": cLWlan11uOui,
       "cLWlan11uOuiIsBeacon": cLWlan11uOuiIsBeacon,
       "cLWlan11uOuiRowStatus": cLWlan11uOuiRowStatus,
       "cLWlan11uOuiStorageType": cLWlan11uOuiStorageType,
       "cLWlan11uRealmTable": cLWlan11uRealmTable,
       "cLWlan11uRealmEntry": cLWlan11uRealmEntry,
       "cLWlan11uRealmIndex": cLWlan11uRealmIndex,
       "cLWlan11uRealmName": cLWlan11uRealmName,
       "cLWlan11uRealmRowStatus": cLWlan11uRealmRowStatus,
       "cLWlan11uRealmEapTable": cLWlan11uRealmEapTable,
       "cLWlan11uRealmEapEntry": cLWlan11uRealmEapEntry,
       "cLWlan11uRealmEapIndex": cLWlan11uRealmEapIndex,
       "cLWlan11uRealmEapMethod": cLWlan11uRealmEapMethod,
       "cLWlan11uRealmEapRowStatus": cLWlan11uRealmEapRowStatus,
       "cLWlan11uRealmEapAuthTable": cLWlan11uRealmEapAuthTable,
       "cLWlan11uRealmEapAuthEntry": cLWlan11uRealmEapAuthEntry,
       "cLWlan11uRealmEapAuthIndex": cLWlan11uRealmEapAuthIndex,
       "cLWlan11uRealmEapAuthMethod": cLWlan11uRealmEapAuthMethod,
       "cLWlan11uRealmEapAuthParam": cLWlan11uRealmEapAuthParam,
       "cLWlan11uRealmEapAuthCredentialType": cLWlan11uRealmEapAuthCredentialType,
       "cLWlan11uRealmEapAuthRowStatus": cLWlan11uRealmEapAuthRowStatus,
       "cLWlan11uDomainTable": cLWlan11uDomainTable,
       "cLWlan11uDomainEntry": cLWlan11uDomainEntry,
       "cLWlan11uDomainIndex": cLWlan11uDomainIndex,
       "cLWlan11uDomainName": cLWlan11uDomainName,
       "cLWlan11uDomainRowStatus": cLWlan11uDomainRowStatus,
       "cLWlan11u3gppTable": cLWlan11u3gppTable,
       "cLWlan11u3gppEntry": cLWlan11u3gppEntry,
       "cLWlan11u3gppIndex": cLWlan11u3gppIndex,
       "cLWlan11u3gppCountryCode": cLWlan11u3gppCountryCode,
       "cLWlan11u3gppNetworkCode": cLWlan11u3gppNetworkCode,
       "cLWlan11u3gppRowStatus": cLWlan11u3gppRowStatus,
       "ciscoLwappWlanServiceAdvertisementConfig": ciscoLwappWlanServiceAdvertisementConfig,
       "cLWlanServiceAdvertisementTable": cLWlanServiceAdvertisementTable,
       "cLWlanServiceAdvertisementEntry": cLWlanServiceAdvertisementEntry,
       "cLWlanServiceAdvertisementStatus": cLWlanServiceAdvertisementStatus,
       "cLWlanServiceAdvertisementMsapServerIndex": cLWlanServiceAdvertisementMsapServerIndex,
       "ciscoLwappWlanHotSpot2Config": ciscoLwappWlanHotSpot2Config,
       "cLWlanHotSpot2OperatorTable": cLWlanHotSpot2OperatorTable,
       "cLWlanHotSpot2OperatorEntry": cLWlanHotSpot2OperatorEntry,
       "cLWlanHotSpot2OperatorIndex": cLWlanHotSpot2OperatorIndex,
       "cLWlanHotSpot2OperatorName": cLWlanHotSpot2OperatorName,
       "cLWlanHotSpot2OperatorLanguage": cLWlanHotSpot2OperatorLanguage,
       "cLWlanHotSpot2OperatorRowStatus": cLWlanHotSpot2OperatorRowStatus,
       "cLWlanHotSpot2PortConfigTable": cLWlanHotSpot2PortConfigTable,
       "cLWlanHotSpot2PortConfigEntry": cLWlanHotSpot2PortConfigEntry,
       "cLWlanHotSpot2PortConfigIndex": cLWlanHotSpot2PortConfigIndex,
       "cLWlanHotSpot2PortConfigIpProtocol": cLWlanHotSpot2PortConfigIpProtocol,
       "cLWlanHotSpot2PortConfigPortNumber": cLWlanHotSpot2PortConfigPortNumber,
       "cLWlanHotSpot2PortConfigStatus": cLWlanHotSpot2PortConfigStatus,
       "cLWlanHotSpot2PortConfigRowStatus": cLWlanHotSpot2PortConfigRowStatus,
       "cLWlanHotSpot2ConfigTable": cLWlanHotSpot2ConfigTable,
       "cLWlanHotSpot2ConfigEntry": cLWlanHotSpot2ConfigEntry,
       "cLWlanHotSpot2WanLinkStatus": cLWlanHotSpot2WanLinkStatus,
       "cLWlanHotSpot2WanSymLinkStatus": cLWlanHotSpot2WanSymLinkStatus,
       "cLWlanHotSpot2WanDownLinkSpeed": cLWlanHotSpot2WanDownLinkSpeed,
       "cLWlanHotSpot2WanUpLinkSpeed": cLWlanHotSpot2WanUpLinkSpeed,
       "ciscoLwappAPGroupNasIdConfig": ciscoLwappAPGroupNasIdConfig,
       "cLAPGroupNasIdConfigTable": cLAPGroupNasIdConfigTable,
       "cLAPGroupNasIdConfigEntry": cLAPGroupNasIdConfigEntry,
       "cLAPGroupNasId": cLAPGroupNasId,
       "ciscoLwappPolicyConfig": ciscoLwappPolicyConfig,
       "cLPolicyConfigTable": cLPolicyConfigTable,
       "cLPolicyConfigEntry": cLPolicyConfigEntry,
       "cLPolicyIndex": cLPolicyIndex,
       "cLPolicyName": cLPolicyName,
       "cLPolicyRoleName": cLPolicyRoleName,
       "cLPolicyEapType": cLPolicyEapType,
       "cLPolicyAclName": cLPolicyAclName,
       "cLPolicyVlanId": cLPolicyVlanId,
       "cLPolicyQosProfile": cLPolicyQosProfile,
       "cLPolicySessionTimeout": cLPolicySessionTimeout,
       "cLPolicySleepTimeout": cLPolicySleepTimeout,
       "cLPolicyRowStatus": cLPolicyRowStatus,
       "cLPolicyFlexAclName": cLPolicyFlexAclName,
       "cLPolicyAvcProfileName": cLPolicyAvcProfileName,
       "cLPolicyMdnsProfileName": cLPolicyMdnsProfileName,
       "cLPolicyFlexVlanId": cLPolicyFlexVlanId,
       "cLPolicyUrlAclName": cLPolicyUrlAclName,
       "cLPolicyOpendnsProfileName": cLPolicyOpendnsProfileName,
       "cLPolicyDeviceTable": cLPolicyDeviceTable,
       "cLPolicyDeviceEntry": cLPolicyDeviceEntry,
       "cLPolicyDeviceIndex": cLPolicyDeviceIndex,
       "cLPolicyDeviceName": cLPolicyDeviceName,
       "cLPolicyDeviceRowStatus": cLPolicyDeviceRowStatus,
       "cLPolicyActiveHoursTable": cLPolicyActiveHoursTable,
       "cLPolicyActiveHoursEntry": cLPolicyActiveHoursEntry,
       "cLPolicyActiveDay": cLPolicyActiveDay,
       "cLPolicyActiveStartTime": cLPolicyActiveStartTime,
       "cLPolicyActiveEndTime": cLPolicyActiveEndTime,
       "cLPolicyActiveHoursRowStatus": cLPolicyActiveHoursRowStatus,
       "cLPolicyWlanSchedulingTable": cLPolicyWlanSchedulingTable,
       "cLPolicyWlanSchedulingEntry": cLPolicyWlanSchedulingEntry,
       "cLPolicyWlanSchedulingDay": cLPolicyWlanSchedulingDay,
       "cLPolicyWlanSchedulingStatus": cLPolicyWlanSchedulingStatus,
       "cLPolicyWlanSchedulingStartTime": cLPolicyWlanSchedulingStartTime,
       "cLPolicyWlanSchedulingEndTime": cLPolicyWlanSchedulingEndTime,
       "cLPolicyWlanSchedulingRowStatus": cLPolicyWlanSchedulingRowStatus,
       "ciscoLwappAPGroupsHyperlocationConfig": ciscoLwappAPGroupsHyperlocationConfig,
       "cLAPGroupsHyperlocationConfigTable": cLAPGroupsHyperlocationConfigTable,
       "cLAPGroupsHyperlocationConfigEntry": cLAPGroupsHyperlocationConfigEntry,
       "cLAPGroupsHyperlocationEnable": cLAPGroupsHyperlocationEnable,
       "cLAPGroupsPakRssiThreshold": cLAPGroupsPakRssiThreshold,
       "cLAPGroupsPakRssiThresholdTrigger": cLAPGroupsPakRssiThresholdTrigger,
       "cLAPGroupsPakRssiNtpIpAddressType": cLAPGroupsPakRssiNtpIpAddressType,
       "cLAPGroupsPakRssiNtpAddress": cLAPGroupsPakRssiNtpAddress,
       "ciscoLwappAPGroupsPortConfig": ciscoLwappAPGroupsPortConfig,
       "cLAPGroupsPortConfigTable": cLAPGroupsPortConfigTable,
       "cLAPGroupsPortConfigEntry": cLAPGroupsPortConfigEntry,
       "cLAPGroupsLANPortNumber": cLAPGroupsLANPortNumber,
       "cLAPGroupsLANPortStatus": cLAPGroupsLANPortStatus,
       "cLAPGroupsLANPortPoeStatus": cLAPGroupsLANPortPoeStatus,
       "cLAPGroupsLANPortRlanName": cLAPGroupsLANPortRlanName,
       "cLAPGroupsLANPortRowStatus": cLAPGroupsLANPortRowStatus,
       "cLAPGroupsExtModuleConfigTable": cLAPGroupsExtModuleConfigTable,
       "cLAPGroupsExtModuleConfigEntry": cLAPGroupsExtModuleConfigEntry,
       "cLAPGroupsExtModuleStatus": cLAPGroupsExtModuleStatus,
       "cLAPGroupsExtModuleRlanName": cLAPGroupsExtModuleRlanName,
       "ciscoLwappAPGroupNtpConfig": ciscoLwappAPGroupNtpConfig,
       "cLwappAPGroupNtpConfigTable": cLwappAPGroupNtpConfigTable,
       "cLAPGroupNtpConfigEntry": cLAPGroupNtpConfigEntry,
       "cLAPGroupNtpIndex": cLAPGroupNtpIndex,
       "cLAPGroupNtpAddressType": cLAPGroupNtpAddressType,
       "cLAPGroupNtpAddress": cLAPGroupNtpAddress,
       "cLAPGroupNtpAuthKeyIndex": cLAPGroupNtpAuthKeyIndex,
       "cLAPGroupNtpAuthEnable": cLAPGroupNtpAuthEnable,
       "cLAPGroupNtpRowStatus": cLAPGroupNtpRowStatus,
       "cLAPGroupNtpAuthKeyConfigTable": cLAPGroupNtpAuthKeyConfigTable,
       "cLAPGroupNtpAuthKeyConfigEntry": cLAPGroupNtpAuthKeyConfigEntry,
       "cLAPGroupNtpAuthKeyListIndex": cLAPGroupNtpAuthKeyListIndex,
       "cLAPGroupNtpAuthKeyFormat": cLAPGroupNtpAuthKeyFormat,
       "cLAPGroupNtpAuthKeyString": cLAPGroupNtpAuthKeyString,
       "cLAPGroupNtpAuthKeyType": cLAPGroupNtpAuthKeyType,
       "cLAPGroupNtpAuthKeyRowStatus": cLAPGroupNtpAuthKeyRowStatus,
       "cLAPGroupNtpServerConfigTable": cLAPGroupNtpServerConfigTable,
       "cLAPGroupNtpServerConfigEntry": cLAPGroupNtpServerConfigEntry,
       "cLAPGroupNtpServerIndex": cLAPGroupNtpServerIndex,
       "cLAPGroupNtpServerAuthEnable": cLAPGroupNtpServerAuthEnable,
       "cLAPGroupNtpServerRowStatus": cLAPGroupNtpServerRowStatus,
       "cLAPGroupGlobalNtpServerConfigTable": cLAPGroupGlobalNtpServerConfigTable,
       "cLAPGroupGlobalNtpServerConfigEntry": cLAPGroupGlobalNtpServerConfigEntry,
       "cLAPGroupGlobalNtpServerIndex": cLAPGroupGlobalNtpServerIndex,
       "cLAPGroupGlobalNtpServerAuth": cLAPGroupGlobalNtpServerAuth,
       "cLAPGroupGlobalNtpServerRowStatus": cLAPGroupGlobalNtpServerRowStatus,
       "ciscoLwappWlanMIBConform": ciscoLwappWlanMIBConform,
       "ciscoLwappWlanMIBCompliances": ciscoLwappWlanMIBCompliances,
       "ciscoLwappWlanMIBCompliance": ciscoLwappWlanMIBCompliance,
       "ciscoLwappWlanMIBComplianceRev1": ciscoLwappWlanMIBComplianceRev1,
       "ciscoLwappWlanMIBComplianceRev2": ciscoLwappWlanMIBComplianceRev2,
       "ciscoLwappWlanMIBComplianceRev3": ciscoLwappWlanMIBComplianceRev3,
       "ciscoLwappWlanMIBComplianceRev4": ciscoLwappWlanMIBComplianceRev4,
       "ciscoLwappWlanMIBComplianceRev5": ciscoLwappWlanMIBComplianceRev5,
       "ciscoLwappWlanMIBComplianceRev6": ciscoLwappWlanMIBComplianceRev6,
       "ciscoLwappWlanMIBComplianceRev7": ciscoLwappWlanMIBComplianceRev7,
       "ciscoLwappWlanMIBComplianceRev8": ciscoLwappWlanMIBComplianceRev8,
       "ciscoLwappWlanMIBComplianceRev9": ciscoLwappWlanMIBComplianceRev9,
       "ciscoLwappWlanMIBComplianceRev10": ciscoLwappWlanMIBComplianceRev10,
       "ciscoLwappWlanMIBComplianceRev11": ciscoLwappWlanMIBComplianceRev11,
       "ciscoLwappWlanMIBComplianceRev12": ciscoLwappWlanMIBComplianceRev12,
       "ciscoLwappWlanMIBGroups": ciscoLwappWlanMIBGroups,
       "ciscoLwappWlanConfigGroup": ciscoLwappWlanConfigGroup,
       "ciscoLwappWlanConfigGroupSup1": ciscoLwappWlanConfigGroupSup1,
       "ciscoLwappWlanConfigClientGroup": ciscoLwappWlanConfigClientGroup,
       "ciscoLwappWlan11uConfigGroup": ciscoLwappWlan11uConfigGroup,
       "ciscoLwappAPGroupsVlanConfigGroup": ciscoLwappAPGroupsVlanConfigGroup,
       "ciscoLwappWlanConfigGroupSup2": ciscoLwappWlanConfigGroupSup2,
       "ciscoLwappWlanConfigClientGroupSup1": ciscoLwappWlanConfigClientGroupSup1,
       "ciscoLwappWlanConfigGroupSup3": ciscoLwappWlanConfigGroupSup3,
       "ciscoLwappWlan11uConfigGroupsup1": ciscoLwappWlan11uConfigGroupsup1,
       "ciscoLwappWlanServiceAdvertisementConfigGroup": ciscoLwappWlanServiceAdvertisementConfigGroup,
       "ciscoLwappWlanHotSpot2ConfigGroup": ciscoLwappWlanHotSpot2ConfigGroup,
       "ciscoLwappWlanIosConfigGroup": ciscoLwappWlanIosConfigGroup,
       "ciscoLwappWlanQosConfigGroup": ciscoLwappWlanQosConfigGroup,
       "ciscoLwappWlanConfigGroupSup4": ciscoLwappWlanConfigGroupSup4,
       "ciscoLwappWlan11uConfigGroupsup2": ciscoLwappWlan11uConfigGroupsup2,
       "ciscoLwappWlanHotSpot2ConfigGroupSup1": ciscoLwappWlanHotSpot2ConfigGroupSup1,
       "ciscoLwappAPGroupsVlanConfigGroupSup1": ciscoLwappAPGroupsVlanConfigGroupSup1,
       "cLAPGroupsVenueConfigGroup": cLAPGroupsVenueConfigGroup,
       "cLAPGroupsMultipleVenueGroup": cLAPGroupsMultipleVenueGroup,
       "ciscoLwappWlanConfigClientGroupSup2": ciscoLwappWlanConfigClientGroupSup2,
       "ciscoLwappWlanConfigFlexibleNetflowGroup": ciscoLwappWlanConfigFlexibleNetflowGroup,
       "ciscoLwappWlanConfigGroupSup5": ciscoLwappWlanConfigGroupSup5,
       "ciscoLwappAPGroupsVlanConfigGroupSup2": ciscoLwappAPGroupsVlanConfigGroupSup2,
       "ciscoLwappWlanConfigGroupSup6": ciscoLwappWlanConfigGroupSup6,
       "ciscoLwappWlanConfigGroupSup7": ciscoLwappWlanConfigGroupSup7,
       "ciscoLwappWlanConfigGroupSup8": ciscoLwappWlanConfigGroupSup8,
       "ciscoLwappWlan11vConfigGroup": ciscoLwappWlan11vConfigGroup,
       "ciscoLwappApGroupConfigGroup": ciscoLwappApGroupConfigGroup,
       "ciscoLwappPolicyConfigGroup": ciscoLwappPolicyConfigGroup,
       "ciscoLwappWlan11kConfigGroup": ciscoLwappWlan11kConfigGroup,
       "ciscoLwappWlan11axConfigGroup": ciscoLwappWlan11axConfigGroup,
       "ciscoLwappApGroupNtpServerGroup": ciscoLwappApGroupNtpServerGroup}
)
