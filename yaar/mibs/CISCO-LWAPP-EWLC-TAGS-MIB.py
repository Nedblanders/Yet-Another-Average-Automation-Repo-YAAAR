# SNMP MIB module (CISCO-LWAPP-EWLC-TAGS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LWAPP-TAGS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:47:57 2026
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
 MacAddress,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoLwappTagsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 987)
)
if mibBuilder.loadTexts:
    ciscoLwappTagsMIB.setRevisions(
        ("2018-09-20 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoLwappTagsMIB.setLastUpdated("201809200000Z")
if mibBuilder.loadTexts:
    ciscoLwappTagsMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoLwappTagsMIB.setContactInfo("Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS Email: cs-wnbu-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoLwappTagsMIB.setDescription("This MIB is intended to be implemented on all those devices operating as Central Controllers (CC) that terminate the Light Weight Access Point Protocol tunnel from Cisco Light-weight LWAPP Access Points. Information represented by this MIB is passed by the controller to those Cisco LWAPP APs, that can operate in stand-alone mode. The relationship between CC and the LWAPP APs can be depicted as follows: +......+ +......+ +......+ +......+ + + + + + + + + + EWLC + + EWLC + + EWLC + + EWLC + + + + + + + + + +......+ +......+ +......+ +......+ .. . . . .. . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ +......+ + + + + + + + + + + + AP + + AP + + AP + + AP + + AP + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ . . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ +......+ + + + + + + + + + + + MN + + MN + + MN + + MN + + MN + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ The LWAPP tunnel exists between the controller and the APs. The MNs communicate with the APs through the protocol defined by the 802.11 standard. LWAPP APs, upon bootup, discover and join one of the controllers and the controller pushes the configuration, that includes the WLAN parameters, to the LWAPP APs. The APs then encapsulate all the 802.11 frames from wireless clients inside LWAPP frames and forward the LWAPP frames to the controller. GLOSSARY Access Point ( AP ) An entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. LWAPP APs encapsulate all the 802.11 frames in LWAPP frames and sends them to the controller to which it is logically connected. Central Controller ( CC ) The central entity that terminates the LWAPP protocol tunnel from the LWAPP APs. Throughout this MIB, this entity is also referred to as 'controller'. Light Weight Access Point Protocol ( LWAPP ) This is a generic protocol that defines the communication between the Access Points and the Central Controller. Mobile Node ( MN ) A roaming 802.11 wireless device in a wireless network associated with an access point. Native VLAN ID A switch port and/or AP can be configured with a 'native VLAN ID'. Untagged or priority-tagged frames are implicitly associated with the native VLAN ID. The default native VLAN ID is '1' if VLAN tagging is enabled. The native VLAN ID is '0' or 'no VLAN ID' if VLAN tagging is not enabled. Remote Edge Access Point ( REAP ) The LWAPP AP that can also act as a stand-alone AP when it loses communication with the controller it was associated with. When REAP can reach the controller (connected state), it gets help from controller to complete client authentication. When a controller is not reachable by REAP, it goes into standalone state and does client authentication by itself. All data packets from clients are either bridged locally (local-switch) or forwarded to the controller (central-switch) depending on the WLAN configuration. Virtual LAN VLAN defined in the IEEE 802.1Q VLAN standard supports logically segmenting of LAN infrastructure into different subnets or workgroups so that packets are switched only between ports within the same VLAN. VLAN ID Each VLAN is identified by a 12-bit 'VLAN ID'. A VLAN ID of '0' is used to indicate 'no VLAN ID'. Valid VLAN IDs range from '1' to '4095'. Home AP A REAP AP can be installed at end-user home. Home AP ethernet port will be connected to DSL or cable modem at home. Home AP will be primed with Controller IP Address so that it will join with controller. REFERENCE [1] Part 11 Wireless LAN Medium Access Control ( MAC ) and Physical Layer ( PHY ) Specifications")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoLwappTagsMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoLwappTagsMIBNotifs = _CiscoLwappTagsMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 0)
)
_CiscoLwappApLocationConfig_ObjectIdentity = ObjectIdentity
ciscoLwappApLocationConfig = _CiscoLwappApLocationConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 0, 13)
)
_CLApLocationConfigTable_Object = MibTable
cLApLocationConfigTable = _CLApLocationConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 0, 13, 1)
)
if mibBuilder.loadTexts:
    cLApLocationConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLApLocationConfigTable.setDescription("This table provides the various AP location config.")
_CLApLocationConfigEntry_Object = MibTableRow
cLApLocationConfigEntry = _CLApLocationConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 0, 13, 1, 1)
)
cLApLocationConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-EWLC-TAGS-MIB", "cLApLocationName"),
)
if mibBuilder.loadTexts:
    cLApLocationConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLApLocationConfigEntry.setDescription("Each entry in this table provides information about the AP location config.")
_CLApLocationName_Type = SnmpAdminString
_CLApLocationName_Object = MibTableColumn
cLApLocationName = _CLApLocationName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 0, 13, 1, 1, 1),
    _CLApLocationName_Type()
)
cLApLocationName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLApLocationName.setStatus("current")
if mibBuilder.loadTexts:
    cLApLocationName.setDescription("This object specifies the name given to the AP location configured to uniquely identify the location.")
_CLApLocationSiteTag_Type = SnmpAdminString
_CLApLocationSiteTag_Object = MibTableColumn
cLApLocationSiteTag = _CLApLocationSiteTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 0, 13, 1, 1, 2),
    _CLApLocationSiteTag_Type()
)
cLApLocationSiteTag.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLApLocationSiteTag.setStatus("current")
if mibBuilder.loadTexts:
    cLApLocationSiteTag.setDescription("This object specifies site tag details for AP location configured.")
_CLApLocationRfTag_Type = SnmpAdminString
_CLApLocationRfTag_Object = MibTableColumn
cLApLocationRfTag = _CLApLocationRfTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 0, 13, 1, 1, 3),
    _CLApLocationRfTag_Type()
)
cLApLocationRfTag.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLApLocationRfTag.setStatus("current")
if mibBuilder.loadTexts:
    cLApLocationRfTag.setDescription("This object specifies RF tag details for AP location configured.")
_CLApLocationPolicyTag_Type = SnmpAdminString
_CLApLocationPolicyTag_Object = MibTableColumn
cLApLocationPolicyTag = _CLApLocationPolicyTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 0, 13, 1, 1, 4),
    _CLApLocationPolicyTag_Type()
)
cLApLocationPolicyTag.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLApLocationPolicyTag.setStatus("current")
if mibBuilder.loadTexts:
    cLApLocationPolicyTag.setDescription("This object specifies policy tag details for AP location configured.")
_CLApLocationConfigRowStatus_Type = RowStatus
_CLApLocationConfigRowStatus_Object = MibTableColumn
cLApLocationConfigRowStatus = _CLApLocationConfigRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 0, 13, 1, 1, 5),
    _CLApLocationConfigRowStatus_Type()
)
cLApLocationConfigRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLApLocationConfigRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLApLocationConfigRowStatus.setDescription("This object specifies the row status of the AP location table.")
_CLApLocationDesc_Type = SnmpAdminString
_CLApLocationDesc_Object = MibTableColumn
cLApLocationDesc = _CLApLocationDesc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 0, 13, 1, 1, 6),
    _CLApLocationDesc_Type()
)
cLApLocationDesc.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLApLocationDesc.setStatus("current")
if mibBuilder.loadTexts:
    cLApLocationDesc.setDescription("This object specifies the description of the location.")
_CiscoLwappAssociatedApsConfig_ObjectIdentity = ObjectIdentity
ciscoLwappAssociatedApsConfig = _CiscoLwappAssociatedApsConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 0, 14)
)
_CLAssociatedApsConfigTable_Object = MibTable
cLAssociatedApsConfigTable = _CLAssociatedApsConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 0, 14, 1)
)
if mibBuilder.loadTexts:
    cLAssociatedApsConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLAssociatedApsConfigTable.setDescription("This table represents the configuration of location tag associated APs on the controller.")
_CLAssociatedApsConfigEntry_Object = MibTableRow
cLAssociatedApsConfigEntry = _CLAssociatedApsConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 0, 14, 1, 1)
)
cLAssociatedApsConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-EWLC-TAGS-MIB", "cLApLocationName"),
    (0, "CISCO-LWAPP-EWLC-TAGS-MIB", "cLAssociatedApsApMac"),
)
if mibBuilder.loadTexts:
    cLAssociatedApsConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLAssociatedApsConfigEntry.setDescription("Each entry in this table provides information about the location tag associated AP config.")
_CLAssociatedApsApMac_Type = MacAddress
_CLAssociatedApsApMac_Object = MibTableColumn
cLAssociatedApsApMac = _CLAssociatedApsApMac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 0, 14, 1, 1, 1),
    _CLAssociatedApsApMac_Type()
)
cLAssociatedApsApMac.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLAssociatedApsApMac.setStatus("current")
if mibBuilder.loadTexts:
    cLAssociatedApsApMac.setDescription("This object specifies the ethernet MAC of the AP and uniquely identifies an entry in this table.")
_CLAssociatedApsConfigRowStatus_Type = RowStatus
_CLAssociatedApsConfigRowStatus_Object = MibTableColumn
cLAssociatedApsConfigRowStatus = _CLAssociatedApsConfigRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 0, 14, 1, 1, 2),
    _CLAssociatedApsConfigRowStatus_Type()
)
cLAssociatedApsConfigRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLAssociatedApsConfigRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLAssociatedApsConfigRowStatus.setDescription("This object specifies the row status of the location tag associated APs table.")
_CiscoLwappTagsMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLwappTagsMIBObjects = _CiscoLwappTagsMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1)
)
_CiscoLwappPolicyTagConfig_ObjectIdentity = ObjectIdentity
ciscoLwappPolicyTagConfig = _CiscoLwappPolicyTagConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 1)
)
_CLPolicyTagConfigTable_Object = MibTable
cLPolicyTagConfigTable = _CLPolicyTagConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cLPolicyTagConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyTagConfigTable.setDescription("This table represents the policy tag configuration of controller. Policy tag is defined as a tag which has a set of WLAN profile names to policy profile names. Policy tag applied to an AP decides the list of SSID gets broadcasted. The SSID properties are defined by both WLAN profile and Policy profile.")
_CLPolicyTagConfigEntry_Object = MibTableRow
cLPolicyTagConfigEntry = _CLPolicyTagConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 1, 1, 1)
)
cLPolicyTagConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-EWLC-TAGS-MIB", "cLPolicyTagName"),
)
if mibBuilder.loadTexts:
    cLPolicyTagConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyTagConfigEntry.setDescription("Each entry represents a conceptual row in cLPolicyTagConfigTable and corresponds to a policy tag in a controller.")


class _CLPolicyTagName_Type(SnmpAdminString):
    """Custom type cLPolicyTagName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLPolicyTagName_Type.__name__ = "SnmpAdminString"
_CLPolicyTagName_Object = MibTableColumn
cLPolicyTagName = _CLPolicyTagName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 1, 1, 1, 1),
    _CLPolicyTagName_Type()
)
cLPolicyTagName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLPolicyTagName.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyTagName.setDescription("This object uniquely identifies an entry in cLPolicyTagConfigTable.")


class _CLPolicyTagDescription_Type(SnmpAdminString):
    """Custom type cLPolicyTagDescription based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLPolicyTagDescription_Type.__name__ = "SnmpAdminString"
_CLPolicyTagDescription_Object = MibTableColumn
cLPolicyTagDescription = _CLPolicyTagDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 1, 1, 1, 2),
    _CLPolicyTagDescription_Type()
)
cLPolicyTagDescription.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLPolicyTagDescription.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyTagDescription.setDescription("This object is used to specify the description of the policy tag.")
_CLPolicyTagRowStatus_Type = RowStatus
_CLPolicyTagRowStatus_Object = MibTableColumn
cLPolicyTagRowStatus = _CLPolicyTagRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 1, 1, 1, 3),
    _CLPolicyTagRowStatus_Type()
)
cLPolicyTagRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyTagRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyTagRowStatus.setDescription("This object specifies the row status of the policy tag table.")
_CLPolicyProfileConfigTable_Object = MibTable
cLPolicyProfileConfigTable = _CLPolicyProfileConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cLPolicyProfileConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyProfileConfigTable.setDescription("This table represents the policy profile configuration of controller.")
_CLPolicyProfileConfigEntry_Object = MibTableRow
cLPolicyProfileConfigEntry = _CLPolicyProfileConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 1, 2, 1)
)
cLPolicyProfileConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-EWLC-TAGS-MIB", "cLPolicyTagName"),
    (0, "CISCO-LWAPP-EWLC-TAGS-MIB", "cLProfileName"),
)
if mibBuilder.loadTexts:
    cLPolicyProfileConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyProfileConfigEntry.setDescription("Each entry represents a conceptual row in CLPolicyProfileConfigEntryTable and corresponds to a policy tag in controller.")


class _CLProfileName_Type(SnmpAdminString):
    """Custom type cLProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLProfileName_Type.__name__ = "SnmpAdminString"
_CLProfileName_Object = MibTableColumn
cLProfileName = _CLProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 1, 2, 1, 1),
    _CLProfileName_Type()
)
cLProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cLProfileName.setDescription("This object uniquely identifies the wlan profile configured to a given policy tag")


class _CLPolicyProfileName_Type(SnmpAdminString):
    """Custom type cLPolicyProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLPolicyProfileName_Type.__name__ = "SnmpAdminString"
_CLPolicyProfileName_Object = MibTableColumn
cLPolicyProfileName = _CLPolicyProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 1, 2, 1, 2),
    _CLPolicyProfileName_Type()
)
cLPolicyProfileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyProfileName.setDescription("This object uniquely identifies the policy profile name that is mapped to the wlan profile part of this policy tag.")
_CLPolicyProfileRowStatus_Type = RowStatus
_CLPolicyProfileRowStatus_Object = MibTableColumn
cLPolicyProfileRowStatus = _CLPolicyProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 1, 2, 1, 3),
    _CLPolicyProfileRowStatus_Type()
)
cLPolicyProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLPolicyProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLPolicyProfileRowStatus.setDescription("This object specifies the row status of the policy tag table.")
_CLRlanPolicyProfileConfigTable_Object = MibTable
cLRlanPolicyProfileConfigTable = _CLRlanPolicyProfileConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cLRlanPolicyProfileConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanPolicyProfileConfigTable.setDescription("This table represents the mapping of the RLAN-policy to the policy tag configuration of controller. Policy tag is defined as a tag which has a set of WLAN and RLAN profile names attached to policy profile names. Policy tag, when used/attached to an AP defines the policy names for RLAN profiles which should be used by the clients associated to the corresponding RLANs.")
_CLRlanPolicyProfileConfigEntry_Object = MibTableRow
cLRlanPolicyProfileConfigEntry = _CLRlanPolicyProfileConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 1, 3, 1)
)
cLRlanPolicyProfileConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-EWLC-TAGS-MIB", "cLPolicyTagName"),
    (0, "CISCO-LWAPP-EWLC-TAGS-MIB", "cLRlanPortID"),
)
if mibBuilder.loadTexts:
    cLRlanPolicyProfileConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanPolicyProfileConfigEntry.setDescription("Each entry represents a conceptual row in cLRlanPolicyProfileConfigTable and corresponds to a RLAN policy associated with the given policy tag")


class _CLRlanPortID_Type(Integer32):
    """Custom type cLRlanPortID based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4),
    )


_CLRlanPortID_Type.__name__ = "Integer32"
_CLRlanPortID_Object = MibTableColumn
cLRlanPortID = _CLRlanPortID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 1, 3, 1, 1),
    _CLRlanPortID_Type()
)
cLRlanPortID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLRlanPortID.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanPortID.setDescription("This object uniquely identifies an entry in cLRlanPolicyProfileConfigTable.")


class _CLRlanProfile_Type(SnmpAdminString):
    """Custom type cLRlanProfile based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRlanProfile_Type.__name__ = "SnmpAdminString"
_CLRlanProfile_Object = MibTableColumn
cLRlanProfile = _CLRlanProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 1, 3, 1, 2),
    _CLRlanProfile_Type()
)
cLRlanProfile.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanProfile.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanProfile.setDescription("This object identifies the RLAN profile associated with the given cLRlanPortID.")


class _CLRlanPolicyProfile_Type(SnmpAdminString):
    """Custom type cLRlanPolicyProfile based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRlanPolicyProfile_Type.__name__ = "SnmpAdminString"
_CLRlanPolicyProfile_Object = MibTableColumn
cLRlanPolicyProfile = _CLRlanPolicyProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 1, 3, 1, 3),
    _CLRlanPolicyProfile_Type()
)
cLRlanPolicyProfile.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRlanPolicyProfile.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanPolicyProfile.setDescription("This object uniquely identifies the RLAN policy profile name that is mapped to the RLAN profile part of this policy tag.")
_CLRlanPolicyProfileRowStatus_Type = RowStatus
_CLRlanPolicyProfileRowStatus_Object = MibTableColumn
cLRlanPolicyProfileRowStatus = _CLRlanPolicyProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 1, 3, 1, 4),
    _CLRlanPolicyProfileRowStatus_Type()
)
cLRlanPolicyProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLRlanPolicyProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLRlanPolicyProfileRowStatus.setDescription("This object specifies the row status of the cLRlanPolicyProfileConfigTable table.")
_CiscoLwappSiteTagConfig_ObjectIdentity = ObjectIdentity
ciscoLwappSiteTagConfig = _CiscoLwappSiteTagConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 2)
)
_CLSiteTagConfigTable_Object = MibTable
cLSiteTagConfigTable = _CLSiteTagConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cLSiteTagConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLSiteTagConfigTable.setDescription("This table represents the site tag configuration of controller. Site tag is defined as a tag which has the AP join profile and the flex profile within it.")
_CLSiteTagConfigEntry_Object = MibTableRow
cLSiteTagConfigEntry = _CLSiteTagConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 2, 1, 1)
)
cLSiteTagConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-EWLC-TAGS-MIB", "cLSiteTagName"),
)
if mibBuilder.loadTexts:
    cLSiteTagConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLSiteTagConfigEntry.setDescription("Each entry represents a conceptual row in cLSiteTagConfigTable and corresponds to an site tag in a controller.")


class _CLSiteTagName_Type(SnmpAdminString):
    """Custom type cLSiteTagName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLSiteTagName_Type.__name__ = "SnmpAdminString"
_CLSiteTagName_Object = MibTableColumn
cLSiteTagName = _CLSiteTagName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 2, 1, 1, 1),
    _CLSiteTagName_Type()
)
cLSiteTagName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLSiteTagName.setStatus("current")
if mibBuilder.loadTexts:
    cLSiteTagName.setDescription("This object uniquely represent the site tag name.")
_CLSiteTagRowStatus_Type = RowStatus
_CLSiteTagRowStatus_Object = MibTableColumn
cLSiteTagRowStatus = _CLSiteTagRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 2, 1, 1, 2),
    _CLSiteTagRowStatus_Type()
)
cLSiteTagRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLSiteTagRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLSiteTagRowStatus.setDescription("This object specifies the row status of the site tag table.")


class _CLApJoinProfName_Type(SnmpAdminString):
    """Custom type cLApJoinProfName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLApJoinProfName_Type.__name__ = "SnmpAdminString"
_CLApJoinProfName_Object = MibTableColumn
cLApJoinProfName = _CLApJoinProfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 2, 1, 1, 3),
    _CLApJoinProfName_Type()
)
cLApJoinProfName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLApJoinProfName.setStatus("current")
if mibBuilder.loadTexts:
    cLApJoinProfName.setDescription("This object specifies the AP join profile name which is part of the site tag.")


class _CLFlexProfName_Type(SnmpAdminString):
    """Custom type cLFlexProfName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLFlexProfName_Type.__name__ = "SnmpAdminString"
_CLFlexProfName_Object = MibTableColumn
cLFlexProfName = _CLFlexProfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 2, 1, 1, 4),
    _CLFlexProfName_Type()
)
cLFlexProfName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLFlexProfName.setStatus("current")
if mibBuilder.loadTexts:
    cLFlexProfName.setDescription("This object specifies the flex profile name which is part of the site tag.")


class _CLSiteTagDescription_Type(SnmpAdminString):
    """Custom type cLSiteTagDescription based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLSiteTagDescription_Type.__name__ = "SnmpAdminString"
_CLSiteTagDescription_Object = MibTableColumn
cLSiteTagDescription = _CLSiteTagDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 2, 1, 1, 5),
    _CLSiteTagDescription_Type()
)
cLSiteTagDescription.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLSiteTagDescription.setStatus("current")
if mibBuilder.loadTexts:
    cLSiteTagDescription.setDescription("This object specifies the description of the site tag.")


class _CLReapSiteUpgradeStart_Type(Integer32):
    """Custom type cLReapSiteUpgradeStart based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("initiatePrimary", 1),
          ("initiateBackup", 2),
          ("abort", 3))
    )


_CLReapSiteUpgradeStart_Type.__name__ = "Integer32"
_CLReapSiteUpgradeStart_Object = MibTableColumn
cLReapSiteUpgradeStart = _CLReapSiteUpgradeStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 2, 1, 1, 6),
    _CLReapSiteUpgradeStart_Type()
)
cLReapSiteUpgradeStart.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLReapSiteUpgradeStart.setStatus("current")
if mibBuilder.loadTexts:
    cLReapSiteUpgradeStart.setDescription("This object specifies the efficient AP image upgrade for the heap group. initiatePrimary - Efficient AP image upgrade for heap group is done with primary initiateBackup - Efficient AP image upgrade for heap group is done with backup abort - Efficient AP image upgrade for heap group is aborted.")


class _CLReapSiteTagStartCertificateDownload_Type(TruthValue):
    """Custom type cLReapSiteTagStartCertificateDownload based on TruthValue"""
    defaultValue = 2


_CLReapSiteTagStartCertificateDownload_Type.__name__ = "TruthValue"
_CLReapSiteTagStartCertificateDownload_Object = MibTableColumn
cLReapSiteTagStartCertificateDownload = _CLReapSiteTagStartCertificateDownload_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 2, 1, 1, 7),
    _CLReapSiteTagStartCertificateDownload_Type()
)
cLReapSiteTagStartCertificateDownload.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLReapSiteTagStartCertificateDownload.setStatus("current")
if mibBuilder.loadTexts:
    cLReapSiteTagStartCertificateDownload.setDescription("This object specifies whether certificate for EAP-TLS is enabled. A value of 'true' indicates that EAP-TLS is enabled. A value of 'false' indicates that EAP-TLS is disabled.")


class _CLIsLocalSite_Type(TruthValue):
    """Custom type cLIsLocalSite based on TruthValue"""
    defaultValue = 1


_CLIsLocalSite_Type.__name__ = "TruthValue"
_CLIsLocalSite_Object = MibTableColumn
cLIsLocalSite = _CLIsLocalSite_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 2, 1, 1, 8),
    _CLIsLocalSite_Type()
)
cLIsLocalSite.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLIsLocalSite.setStatus("current")
if mibBuilder.loadTexts:
    cLIsLocalSite.setDescription("This object specifies whether local site is enabled or not. A value of 'true' indicates that local site is enabled. A value of 'false' indicates that local site is disabled.")
_CiscoLwappRfTagConfig_ObjectIdentity = ObjectIdentity
ciscoLwappRfTagConfig = _CiscoLwappRfTagConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 3)
)
_CLRfTagConfigTable_Object = MibTable
cLRfTagConfigTable = _CLRfTagConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cLRfTagConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLRfTagConfigTable.setDescription("This table represents the RF tag configuration of controller. RF tag is defined as a tag which has a couple of RF profiles attached to it corresponding to 11z and 11b/g radios.")
_CLRfTagConfigEntry_Object = MibTableRow
cLRfTagConfigEntry = _CLRfTagConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 3, 1, 1)
)
cLRfTagConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-EWLC-TAGS-MIB", "cLRfTagName"),
)
if mibBuilder.loadTexts:
    cLRfTagConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLRfTagConfigEntry.setDescription("Each entry represents a conceptual row in cLRFTagConfigTable and corresponds to an RF tag in a Controller.")


class _CLRfTagName_Type(SnmpAdminString):
    """Custom type cLRfTagName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLRfTagName_Type.__name__ = "SnmpAdminString"
_CLRfTagName_Object = MibTableColumn
cLRfTagName = _CLRfTagName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 3, 1, 1, 1),
    _CLRfTagName_Type()
)
cLRfTagName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLRfTagName.setStatus("current")
if mibBuilder.loadTexts:
    cLRfTagName.setDescription("This object uniquely identifies an RF tag entry in cLRFTagConfigTable.")
_CLRfTagRowStatus_Type = RowStatus
_CLRfTagRowStatus_Object = MibTableColumn
cLRfTagRowStatus = _CLRfTagRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 3, 1, 1, 2),
    _CLRfTagRowStatus_Type()
)
cLRfTagRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLRfTagRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLRfTagRowStatus.setDescription("This object specifies the row status of the RF tag table.")


class _CL11aRfProfName_Type(SnmpAdminString):
    """Custom type cL11aRfProfName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CL11aRfProfName_Type.__name__ = "SnmpAdminString"
_CL11aRfProfName_Object = MibTableColumn
cL11aRfProfName = _CL11aRfProfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 3, 1, 1, 3),
    _CL11aRfProfName_Type()
)
cL11aRfProfName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cL11aRfProfName.setStatus("current")
if mibBuilder.loadTexts:
    cL11aRfProfName.setDescription("This object identifies the 802.11a RF profile configured under RF tag.")


class _CL11bRfProfName_Type(SnmpAdminString):
    """Custom type cL11bRfProfName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CL11bRfProfName_Type.__name__ = "SnmpAdminString"
_CL11bRfProfName_Object = MibTableColumn
cL11bRfProfName = _CL11bRfProfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 3, 1, 1, 4),
    _CL11bRfProfName_Type()
)
cL11bRfProfName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cL11bRfProfName.setStatus("current")
if mibBuilder.loadTexts:
    cL11bRfProfName.setDescription("This object specifies the 802.11b RF profile configured under RF tag.")


class _CLRfTagDescription_Type(SnmpAdminString):
    """Custom type cLRfTagDescription based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CLRfTagDescription_Type.__name__ = "SnmpAdminString"
_CLRfTagDescription_Object = MibTableColumn
cLRfTagDescription = _CLRfTagDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 3, 1, 1, 5),
    _CLRfTagDescription_Type()
)
cLRfTagDescription.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLRfTagDescription.setStatus("current")
if mibBuilder.loadTexts:
    cLRfTagDescription.setDescription("This object specifies the description of the RF tag.")


class _CL6GHzBandRfProfName_Type(SnmpAdminString):
    """Custom type cL6GHzBandRfProfName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CL6GHzBandRfProfName_Type.__name__ = "SnmpAdminString"
_CL6GHzBandRfProfName_Object = MibTableColumn
cL6GHzBandRfProfName = _CL6GHzBandRfProfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 3, 1, 1, 6),
    _CL6GHzBandRfProfName_Type()
)
cL6GHzBandRfProfName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cL6GHzBandRfProfName.setStatus("current")
if mibBuilder.loadTexts:
    cL6GHzBandRfProfName.setDescription("This object specifies the 802.11 6GHz RF profile configured under RF tag.")
_CiscoLwappApTag_ObjectIdentity = ObjectIdentity
ciscoLwappApTag = _CiscoLwappApTag_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 4)
)
_CLApConfigTagTable_Object = MibTable
cLApConfigTagTable = _CLApConfigTagTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cLApConfigTagTable.setStatus("current")
if mibBuilder.loadTexts:
    cLApConfigTagTable.setDescription("This table provides the mapping of AP to the various tags.")
_CLApConfigTagEntry_Object = MibTableRow
cLApConfigTagEntry = _CLApConfigTagEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 4, 1, 1)
)
cLApConfigTagEntry.setIndexNames(
    (0, "CISCO-LWAPP-EWLC-TAGS-MIB", "cLApConfigTagSysMacAddress"),
)
if mibBuilder.loadTexts:
    cLApConfigTagEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLApConfigTagEntry.setDescription("Each entry in this table provides information about the tags that the AP is mapped to.")
_CLApConfigTagSysMacAddress_Type = MacAddress
_CLApConfigTagSysMacAddress_Object = MibTableColumn
cLApConfigTagSysMacAddress = _CLApConfigTagSysMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 4, 1, 1, 1),
    _CLApConfigTagSysMacAddress_Type()
)
cLApConfigTagSysMacAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLApConfigTagSysMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    cLApConfigTagSysMacAddress.setDescription("This object specifies the ethernet MAC of the AP and uniquely identifies an entry in this table.")


class _CLApConfigPolicyTagName_Type(SnmpAdminString):
    """Custom type cLApConfigPolicyTagName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLApConfigPolicyTagName_Type.__name__ = "SnmpAdminString"
_CLApConfigPolicyTagName_Object = MibTableColumn
cLApConfigPolicyTagName = _CLApConfigPolicyTagName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 4, 1, 1, 2),
    _CLApConfigPolicyTagName_Type()
)
cLApConfigPolicyTagName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLApConfigPolicyTagName.setStatus("current")
if mibBuilder.loadTexts:
    cLApConfigPolicyTagName.setDescription("This object specifies the policy tag that is configured for a particular AP with cLApTagSysMacAddress as its ethernet mac.")


class _CLApConfigRfTagName_Type(SnmpAdminString):
    """Custom type cLApConfigRfTagName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLApConfigRfTagName_Type.__name__ = "SnmpAdminString"
_CLApConfigRfTagName_Object = MibTableColumn
cLApConfigRfTagName = _CLApConfigRfTagName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 4, 1, 1, 3),
    _CLApConfigRfTagName_Type()
)
cLApConfigRfTagName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLApConfigRfTagName.setStatus("current")
if mibBuilder.loadTexts:
    cLApConfigRfTagName.setDescription("This object specifies the RF tag that is configured for a particular AP with cLApTagSysMacAddress as its ethernet mac.")


class _CLApConfigSiteTagName_Type(SnmpAdminString):
    """Custom type cLApConfigSiteTagName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLApConfigSiteTagName_Type.__name__ = "SnmpAdminString"
_CLApConfigSiteTagName_Object = MibTableColumn
cLApConfigSiteTagName = _CLApConfigSiteTagName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 4, 1, 1, 4),
    _CLApConfigSiteTagName_Type()
)
cLApConfigSiteTagName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLApConfigSiteTagName.setStatus("current")
if mibBuilder.loadTexts:
    cLApConfigSiteTagName.setDescription("This object specifies the site tag that is configured a particular AP with cLApTagSysMacAddress as its ethernet mac.")
_CLApConfigTagRowStatus_Type = RowStatus
_CLApConfigTagRowStatus_Object = MibTableColumn
cLApConfigTagRowStatus = _CLApConfigTagRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 4, 1, 1, 5),
    _CLApConfigTagRowStatus_Type()
)
cLApConfigTagRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLApConfigTagRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLApConfigTagRowStatus.setDescription("This object specifies the row status of the site tag table.")
_CLApTagSrcTable_Object = MibTable
cLApTagSrcTable = _CLApTagSrcTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cLApTagSrcTable.setStatus("current")
if mibBuilder.loadTexts:
    cLApTagSrcTable.setDescription("This table provides the details on various AP filter source configuration.")
_CLApTagSrcEntry_Object = MibTableRow
cLApTagSrcEntry = _CLApTagSrcEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 4, 2, 1)
)
cLApTagSrcEntry.setIndexNames(
    (0, "CISCO-LWAPP-EWLC-TAGS-MIB", "cLApTagSrcPriority"),
)
if mibBuilder.loadTexts:
    cLApTagSrcEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLApTagSrcEntry.setDescription("Each entry in this table provides information about the AP filter priority source config.")


class _CLApTagSrcPriority_Type(Integer32):
    """Custom type cLApTagSrcPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 127),
    )


_CLApTagSrcPriority_Type.__name__ = "Integer32"
_CLApTagSrcPriority_Object = MibTableColumn
cLApTagSrcPriority = _CLApTagSrcPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 4, 2, 1, 1),
    _CLApTagSrcPriority_Type()
)
cLApTagSrcPriority.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLApTagSrcPriority.setStatus("current")
if mibBuilder.loadTexts:
    cLApTagSrcPriority.setDescription("This object specifies the priority given to the AP filter tag source.")
_CLApTagSrcRowStatus_Type = RowStatus
_CLApTagSrcRowStatus_Object = MibTableColumn
cLApTagSrcRowStatus = _CLApTagSrcRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 4, 2, 1, 2),
    _CLApTagSrcRowStatus_Type()
)
cLApTagSrcRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLApTagSrcRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLApTagSrcRowStatus.setDescription("This object specifies the row status of the AP filter tag source table.")


class _CLApTagSrcList_Type(Integer32):
    """Custom type cLApTagSrcList based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("static", 2),
          ("filter", 3),
          ("ap", 4),
          ("default", 5),
          ("location", 6))
    )


_CLApTagSrcList_Type.__name__ = "Integer32"
_CLApTagSrcList_Object = MibTableColumn
cLApTagSrcList = _CLApTagSrcList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 4, 2, 1, 3),
    _CLApTagSrcList_Type()
)
cLApTagSrcList.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLApTagSrcList.setStatus("current")
if mibBuilder.loadTexts:
    cLApTagSrcList.setDescription("This object specifies the list sources for AP tags. none - Invalid static - per AP static configuration filter - The tag details for the AP is taken from the active filter. ap - tags received from AP during AP join. default - default tags. location - tags configured under user defined Location construct.")
_CiscoLwappApFilter_ObjectIdentity = ObjectIdentity
ciscoLwappApFilter = _CiscoLwappApFilter_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 5)
)
_CLApFilterTable_Object = MibTable
cLApFilterTable = _CLApFilterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cLApFilterTable.setStatus("current")
if mibBuilder.loadTexts:
    cLApFilterTable.setDescription("This table provides the various AP filter config.")
_CLApFilterEntry_Object = MibTableRow
cLApFilterEntry = _CLApFilterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 5, 1, 1)
)
cLApFilterEntry.setIndexNames(
    (0, "CISCO-LWAPP-EWLC-TAGS-MIB", "cLApFilterName"),
)
if mibBuilder.loadTexts:
    cLApFilterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLApFilterEntry.setDescription("Each entry in this table provides information about the AP filter config.")


class _CLApFilterName_Type(SnmpAdminString):
    """Custom type cLApFilterName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLApFilterName_Type.__name__ = "SnmpAdminString"
_CLApFilterName_Object = MibTableColumn
cLApFilterName = _CLApFilterName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 5, 1, 1, 1),
    _CLApFilterName_Type()
)
cLApFilterName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLApFilterName.setStatus("current")
if mibBuilder.loadTexts:
    cLApFilterName.setDescription("This object specifies the name given to the AP filter configured to uniquely identify the filter.")
_CLApFilterRowStatus_Type = RowStatus
_CLApFilterRowStatus_Object = MibTableColumn
cLApFilterRowStatus = _CLApFilterRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 5, 1, 1, 2),
    _CLApFilterRowStatus_Type()
)
cLApFilterRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLApFilterRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLApFilterRowStatus.setDescription("This object specifies the row status of the AP filter table.")
_CLApFilterNameApNameRule_Type = SnmpAdminString
_CLApFilterNameApNameRule_Object = MibTableColumn
cLApFilterNameApNameRule = _CLApFilterNameApNameRule_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 5, 1, 1, 3),
    _CLApFilterNameApNameRule_Type()
)
cLApFilterNameApNameRule.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLApFilterNameApNameRule.setStatus("current")
if mibBuilder.loadTexts:
    cLApFilterNameApNameRule.setDescription("This object specifies AP name string based on which AP filter is configured.")
_CLApFilterPolicyTag_Type = SnmpAdminString
_CLApFilterPolicyTag_Object = MibTableColumn
cLApFilterPolicyTag = _CLApFilterPolicyTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 5, 1, 1, 4),
    _CLApFilterPolicyTag_Type()
)
cLApFilterPolicyTag.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLApFilterPolicyTag.setStatus("current")
if mibBuilder.loadTexts:
    cLApFilterPolicyTag.setDescription("This object specifies policy tag details for AP filter configured.")
_CLApFilterSiteTag_Type = SnmpAdminString
_CLApFilterSiteTag_Object = MibTableColumn
cLApFilterSiteTag = _CLApFilterSiteTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 5, 1, 1, 5),
    _CLApFilterSiteTag_Type()
)
cLApFilterSiteTag.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLApFilterSiteTag.setStatus("current")
if mibBuilder.loadTexts:
    cLApFilterSiteTag.setDescription("This object specifies site tag details for AP filter configured.")
_CLApFilterRfTag_Type = SnmpAdminString
_CLApFilterRfTag_Object = MibTableColumn
cLApFilterRfTag = _CLApFilterRfTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 5, 1, 1, 6),
    _CLApFilterRfTag_Type()
)
cLApFilterRfTag.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLApFilterRfTag.setStatus("current")
if mibBuilder.loadTexts:
    cLApFilterRfTag.setDescription("This object specifies RF tag details for AP filter configured.")
_CLApFilterPriorityTable_Object = MibTable
cLApFilterPriorityTable = _CLApFilterPriorityTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 5, 2)
)
if mibBuilder.loadTexts:
    cLApFilterPriorityTable.setStatus("current")
if mibBuilder.loadTexts:
    cLApFilterPriorityTable.setDescription("This table provides the various AP filter config.")
_CLApFilterPriorityEntry_Object = MibTableRow
cLApFilterPriorityEntry = _CLApFilterPriorityEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 5, 2, 1)
)
cLApFilterPriorityEntry.setIndexNames(
    (0, "CISCO-LWAPP-EWLC-TAGS-MIB", "cLApFilterPriority"),
)
if mibBuilder.loadTexts:
    cLApFilterPriorityEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLApFilterPriorityEntry.setDescription("Each entry in this table provides information about the AP filter priority config.")


class _CLApFilterPriority_Type(Integer32):
    """Custom type cLApFilterPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1023),
    )


_CLApFilterPriority_Type.__name__ = "Integer32"
_CLApFilterPriority_Object = MibTableColumn
cLApFilterPriority = _CLApFilterPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 5, 2, 1, 1),
    _CLApFilterPriority_Type()
)
cLApFilterPriority.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLApFilterPriority.setStatus("current")
if mibBuilder.loadTexts:
    cLApFilterPriority.setDescription("This object specifies the priority given to the AP filter that is configured uniquely.")
_CLApFilterPriorityRowStatus_Type = RowStatus
_CLApFilterPriorityRowStatus_Object = MibTableColumn
cLApFilterPriorityRowStatus = _CLApFilterPriorityRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 5, 2, 1, 2),
    _CLApFilterPriorityRowStatus_Type()
)
cLApFilterPriorityRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLApFilterPriorityRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLApFilterPriorityRowStatus.setDescription("This object specifies the row status of the AP filter priority table.")
_CLApFilterPriorityFilterName_Type = SnmpAdminString
_CLApFilterPriorityFilterName_Object = MibTableColumn
cLApFilterPriorityFilterName = _CLApFilterPriorityFilterName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 1, 5, 2, 1, 3),
    _CLApFilterPriorityFilterName_Type()
)
cLApFilterPriorityFilterName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLApFilterPriorityFilterName.setStatus("current")
if mibBuilder.loadTexts:
    cLApFilterPriorityFilterName.setDescription("This object specifies AP name for which the priority is been set.")
_CiscoLwappTagsMIBConform_ObjectIdentity = ObjectIdentity
ciscoLwappTagsMIBConform = _CiscoLwappTagsMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 2)
)
_CiscoLwappTagsMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoLwappTagsMIBCompliances = _CiscoLwappTagsMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 2, 1)
)
_CiscoLwappTagsMIBGroups_ObjectIdentity = ObjectIdentity
ciscoLwappTagsMIBGroups = _CiscoLwappTagsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 2, 2)
)

# Managed Objects groups

ciscoLwappTagsConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 2, 2, 1)
)
ciscoLwappTagsConfigGroup.setObjects(
      *(("CISCO-LWAPP-EWLC-TAGS-MIB", "cLPolicyTagDescription"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLPolicyTagRowStatus"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLPolicyProfileName"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLPolicyProfileRowStatus"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLRfTagRowStatus"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLRfTagDescription"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cL11aRfProfName"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cL11bRfProfName"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cL6GHzBandRfProfName"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLSiteTagRowStatus"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLApJoinProfName"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLFlexProfName"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLSiteTagDescription"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLReapSiteUpgradeStart"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLReapSiteTagStartCertificateDownload"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLIsLocalSite"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLApConfigPolicyTagName"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLApConfigRfTagName"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLApConfigSiteTagName"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLApConfigTagRowStatus"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLApTagSrcRowStatus"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLApTagSrcList"))
)
if mibBuilder.loadTexts:
    ciscoLwappTagsConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappTagsConfigGroup.setDescription("This collection of objects represent the Policy tags configuration.")

ciscoLwappFilterConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 2, 2, 2)
)
ciscoLwappFilterConfigGroup.setObjects(
      *(("CISCO-LWAPP-EWLC-TAGS-MIB", "cLApFilterRowStatus"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLApFilterNameApNameRule"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLApFilterPolicyTag"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLApFilterRfTag"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLApFilterSiteTag"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLApFilterPriorityRowStatus"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLApFilterPriorityFilterName"))
)
if mibBuilder.loadTexts:
    ciscoLwappFilterConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappFilterConfigGroup.setDescription("This collection of objects represent the AP filter configuration.")

ciscoLwappRlanConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 2, 2, 3)
)
ciscoLwappRlanConfigGroup.setObjects(
      *(("CISCO-LWAPP-EWLC-TAGS-MIB", "cLRlanPolicyProfile"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLRlanPolicyProfileRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoLwappRlanConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappRlanConfigGroup.setDescription("This collection of objects represent the Rlan policy configuration.")

ciscoLwappApLocationConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 2, 2, 4)
)
ciscoLwappApLocationConfigGroup.setObjects(
      *(("CISCO-LWAPP-EWLC-TAGS-MIB", "cLApLocationSiteTag"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLApLocationRfTag"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLApLocationPolicyTag"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLApLocationConfigRowStatus"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLApLocationDesc"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "cLAssociatedApsConfigRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoLwappApLocationConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappApLocationConfigGroup.setDescription("This collection of objects represent the AP Location configuration.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoLwappTagsMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 987, 2, 1, 1)
)
ciscoLwappTagsMIBCompliance.setObjects(
      *(("CISCO-LWAPP-EWLC-TAGS-MIB", "ciscoLwappTagsConfigGroup"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "ciscoLwappFilterConfigGroup"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "ciscoLwappRlanConfigGroup"),
        ("CISCO-LWAPP-EWLC-TAGS-MIB", "ciscoLwappApLocationConfigGroup"))
)
if mibBuilder.loadTexts:
    ciscoLwappTagsMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappTagsMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappTagsMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LWAPP-EWLC-TAGS-MIB",
    **{"ciscoLwappTagsMIB": ciscoLwappTagsMIB,
       "ciscoLwappTagsMIBNotifs": ciscoLwappTagsMIBNotifs,
       "ciscoLwappApLocationConfig": ciscoLwappApLocationConfig,
       "cLApLocationConfigTable": cLApLocationConfigTable,
       "cLApLocationConfigEntry": cLApLocationConfigEntry,
       "cLApLocationName": cLApLocationName,
       "cLApLocationSiteTag": cLApLocationSiteTag,
       "cLApLocationRfTag": cLApLocationRfTag,
       "cLApLocationPolicyTag": cLApLocationPolicyTag,
       "cLApLocationConfigRowStatus": cLApLocationConfigRowStatus,
       "cLApLocationDesc": cLApLocationDesc,
       "ciscoLwappAssociatedApsConfig": ciscoLwappAssociatedApsConfig,
       "cLAssociatedApsConfigTable": cLAssociatedApsConfigTable,
       "cLAssociatedApsConfigEntry": cLAssociatedApsConfigEntry,
       "cLAssociatedApsApMac": cLAssociatedApsApMac,
       "cLAssociatedApsConfigRowStatus": cLAssociatedApsConfigRowStatus,
       "ciscoLwappTagsMIBObjects": ciscoLwappTagsMIBObjects,
       "ciscoLwappPolicyTagConfig": ciscoLwappPolicyTagConfig,
       "cLPolicyTagConfigTable": cLPolicyTagConfigTable,
       "cLPolicyTagConfigEntry": cLPolicyTagConfigEntry,
       "cLPolicyTagName": cLPolicyTagName,
       "cLPolicyTagDescription": cLPolicyTagDescription,
       "cLPolicyTagRowStatus": cLPolicyTagRowStatus,
       "cLPolicyProfileConfigTable": cLPolicyProfileConfigTable,
       "cLPolicyProfileConfigEntry": cLPolicyProfileConfigEntry,
       "cLProfileName": cLProfileName,
       "cLPolicyProfileName": cLPolicyProfileName,
       "cLPolicyProfileRowStatus": cLPolicyProfileRowStatus,
       "cLRlanPolicyProfileConfigTable": cLRlanPolicyProfileConfigTable,
       "cLRlanPolicyProfileConfigEntry": cLRlanPolicyProfileConfigEntry,
       "cLRlanPortID": cLRlanPortID,
       "cLRlanProfile": cLRlanProfile,
       "cLRlanPolicyProfile": cLRlanPolicyProfile,
       "cLRlanPolicyProfileRowStatus": cLRlanPolicyProfileRowStatus,
       "ciscoLwappSiteTagConfig": ciscoLwappSiteTagConfig,
       "cLSiteTagConfigTable": cLSiteTagConfigTable,
       "cLSiteTagConfigEntry": cLSiteTagConfigEntry,
       "cLSiteTagName": cLSiteTagName,
       "cLSiteTagRowStatus": cLSiteTagRowStatus,
       "cLApJoinProfName": cLApJoinProfName,
       "cLFlexProfName": cLFlexProfName,
       "cLSiteTagDescription": cLSiteTagDescription,
       "cLReapSiteUpgradeStart": cLReapSiteUpgradeStart,
       "cLReapSiteTagStartCertificateDownload": cLReapSiteTagStartCertificateDownload,
       "cLIsLocalSite": cLIsLocalSite,
       "ciscoLwappRfTagConfig": ciscoLwappRfTagConfig,
       "cLRfTagConfigTable": cLRfTagConfigTable,
       "cLRfTagConfigEntry": cLRfTagConfigEntry,
       "cLRfTagName": cLRfTagName,
       "cLRfTagRowStatus": cLRfTagRowStatus,
       "cL11aRfProfName": cL11aRfProfName,
       "cL11bRfProfName": cL11bRfProfName,
       "cLRfTagDescription": cLRfTagDescription,
       "cL6GHzBandRfProfName": cL6GHzBandRfProfName,
       "ciscoLwappApTag": ciscoLwappApTag,
       "cLApConfigTagTable": cLApConfigTagTable,
       "cLApConfigTagEntry": cLApConfigTagEntry,
       "cLApConfigTagSysMacAddress": cLApConfigTagSysMacAddress,
       "cLApConfigPolicyTagName": cLApConfigPolicyTagName,
       "cLApConfigRfTagName": cLApConfigRfTagName,
       "cLApConfigSiteTagName": cLApConfigSiteTagName,
       "cLApConfigTagRowStatus": cLApConfigTagRowStatus,
       "cLApTagSrcTable": cLApTagSrcTable,
       "cLApTagSrcEntry": cLApTagSrcEntry,
       "cLApTagSrcPriority": cLApTagSrcPriority,
       "cLApTagSrcRowStatus": cLApTagSrcRowStatus,
       "cLApTagSrcList": cLApTagSrcList,
       "ciscoLwappApFilter": ciscoLwappApFilter,
       "cLApFilterTable": cLApFilterTable,
       "cLApFilterEntry": cLApFilterEntry,
       "cLApFilterName": cLApFilterName,
       "cLApFilterRowStatus": cLApFilterRowStatus,
       "cLApFilterNameApNameRule": cLApFilterNameApNameRule,
       "cLApFilterPolicyTag": cLApFilterPolicyTag,
       "cLApFilterSiteTag": cLApFilterSiteTag,
       "cLApFilterRfTag": cLApFilterRfTag,
       "cLApFilterPriorityTable": cLApFilterPriorityTable,
       "cLApFilterPriorityEntry": cLApFilterPriorityEntry,
       "cLApFilterPriority": cLApFilterPriority,
       "cLApFilterPriorityRowStatus": cLApFilterPriorityRowStatus,
       "cLApFilterPriorityFilterName": cLApFilterPriorityFilterName,
       "ciscoLwappTagsMIBConform": ciscoLwappTagsMIBConform,
       "ciscoLwappTagsMIBCompliances": ciscoLwappTagsMIBCompliances,
       "ciscoLwappTagsMIBCompliance": ciscoLwappTagsMIBCompliance,
       "ciscoLwappTagsMIBGroups": ciscoLwappTagsMIBGroups,
       "ciscoLwappTagsConfigGroup": ciscoLwappTagsConfigGroup,
       "ciscoLwappFilterConfigGroup": ciscoLwappFilterConfigGroup,
       "ciscoLwappRlanConfigGroup": ciscoLwappRlanConfigGroup,
       "ciscoLwappApLocationConfigGroup": ciscoLwappApLocationConfigGroup}
)
