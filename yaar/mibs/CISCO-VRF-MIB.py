# SNMP MIB module (CISCO-VRF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VRF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:17:26 2026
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

(InterfaceIndex,
 ifIndex,
 ifName) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "ifIndex",
    "ifName")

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

ciscoVrfMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 711)
)
if mibBuilder.loadTexts:
    ciscoVrfMIB.setRevisions(
        ("2009-12-10 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoVrfMIB.setLastUpdated("200912100000Z")
if mibBuilder.loadTexts:
    ciscoVrfMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVrfMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoVrfMIB.setDescription("The MIB module for provisioning and managing network virtualization features. This module provides manageability for VRF, VRF-Lite and vNET. VRF stands for Virtual Routing and Forwarding. VRF is an extension of IP routing that provides multiple routing instances. VRF provides independent routing instances and hence the same or over-lapping addresses can be used without conflicting each other. VRFs are used in conjunction with MPLS VPN to provide traffic separation between multiple VPN customers. A VRF-Lite enabled device implements VRFs and does not require MPLS for end to end communication. Instead of using MPLS labels, VRF-Lite uses the interfaces to distinguish routes for different VPNs. VRF-Lite forms virtual packet-forwarding tables by associating one or more interfaces with each VRF, and interfaces cannot belong to more than one VRF at any time. VRF-Lite is an IP based hop-by-hop virtualization mechanism and it involves complex configuration of every hop in the network. vNET, virtual network, is also an IP based hop-by-hop mechanism that can provide end-to-end virtualization of the network. vNET greatly reduces the complexity in VRF-Lite deployment. This MIB module will allow the user to perform the following * Create and monitor VRFs * Group VRFs to create VRF List * Associate/Dis-associate interface to/from a VRF * Enable vNET trunking on an interface * Specify VRF list per trunk")


# Types definitions


# TEXTUAL-CONVENTIONS



class CvVrfIfType(TextualConvention, Integer32):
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
        *(("vNETTrunkSI", 1),
          ("vNETEdge", 2),
          ("vrfEdge", 3))
    )

    if mibBuilder.loadTexts:
        description = "The type value denotes the manner in which the interface is used. vNETTrunkSI(1) : The sub-interface is created under a vNET trunk interface to carry vNET tagged traffic belonging to a VRF. vNETEdge(2) : The interface is assigned to a VRF which is tagged with a vNET tag. vrfEdge(3) : The interface is assigned to an untagged VRF."


class CvVnetTagOrZero(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(2, 4094),
    )

    if mibBuilder.loadTexts:
        description = "The tag value assigned to a vNET. The tag value is global, meaning on each router, the same vNET must be assigned the same numerical tag value. This is assigned by the system operator or NMS or through a network tag distribution mechanism. The valid tag value is ranged from 2 to 4094. Traffic that carries a vNET tag is called tagged traffic. On the other hand, traffic that does not carry a vNET tag is called untagged traffic. A vNET is defined as a VRF with a tag assigned. A valid tag value assigned to a VRF indicates it is a vNET. Zero(0) is a special value and its meaning should be interpreted in conjunction with the object definition using this type."


# MIB Managed Objects in the order of their OIDs

_CiscoVrfMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoVrfMIBNotifs = _CiscoVrfMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 0)
)
_CiscoVrfMIBObjects_ObjectIdentity = ObjectIdentity
ciscoVrfMIBObjects = _CiscoVrfMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1)
)
_CvVrf_ObjectIdentity = ObjectIdentity
cvVrf = _CvVrf_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 1)
)
_CvVrfTable_Object = MibTable
cvVrfTable = _CvVrfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cvVrfTable.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfTable.setDescription("This table contains entries representing a VRF - Virtual Routing and Forwarding instance. There will be an entry for each VRF instance created in the system.")
_CvVrfEntry_Object = MibTableRow
cvVrfEntry = _CvVrfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 1, 1, 1)
)
cvVrfEntry.setIndexNames(
    (0, "CISCO-VRF-MIB", "cvVrfIndex"),
)
if mibBuilder.loadTexts:
    cvVrfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfEntry.setDescription("An entry representing the information pertaining to a virtual routing and forwarding instance.")


class _CvVrfIndex_Type(Unsigned32):
    """Custom type cvVrfIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CvVrfIndex_Type.__name__ = "Unsigned32"
_CvVrfIndex_Object = MibTableColumn
cvVrfIndex = _CvVrfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 1, 1, 1, 1),
    _CvVrfIndex_Type()
)
cvVrfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvVrfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfIndex.setDescription("An identifier that is assigned to each VRF and is used to uniquely identify it. The uniqueness of this identifier is restricted only to this device.")


class _CvVrfName_Type(SnmpAdminString):
    """Custom type cvVrfName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CvVrfName_Type.__name__ = "SnmpAdminString"
_CvVrfName_Object = MibTableColumn
cvVrfName = _CvVrfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 1, 1, 1, 2),
    _CvVrfName_Type()
)
cvVrfName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvVrfName.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfName.setDescription("The human-readable name of the VRF instance. This name uniquely identifies the VRF instance in the system. This object is mandatory for creating an entry in this table.")


class _CvVrfVnetTag_Type(CvVnetTagOrZero):
    """Custom type cvVrfVnetTag based on CvVnetTagOrZero"""
    defaultValue = 0

    subtypeSpec = CvVnetTagOrZero.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(2, 4094),
    )


_CvVrfVnetTag_Type.__name__ = "CvVnetTagOrZero"
_CvVrfVnetTag_Object = MibTableColumn
cvVrfVnetTag = _CvVrfVnetTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 1, 1, 1, 3),
    _CvVrfVnetTag_Type()
)
cvVrfVnetTag.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvVrfVnetTag.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfVnetTag.setDescription("The vNET tag assigned to this VRF instance. A value of zero(0) indicates the VRF instance is not a vNET and such vrf could be part of a VRF-Lite or MPLS deployment. A set with a value of zero(0) will remove the vNET tag assigned to this VRF. The value of this object can be changed even when cvVrfRowStatus is having a value of active(1).")


class _CvVrfOperStatus_Type(Integer32):
    """Custom type cvVrfOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )


_CvVrfOperStatus_Type.__name__ = "Integer32"
_CvVrfOperStatus_Object = MibTableColumn
cvVrfOperStatus = _CvVrfOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 1, 1, 1, 4),
    _CvVrfOperStatus_Type()
)
cvVrfOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvVrfOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfOperStatus.setDescription("Denotes whether a VRF is operational or not. A VRF is up(1) when at least one interface associated with the VRF, which ifOperStatus is up(1). A VRF is down(2) when: a. There does not exist at least one interface whose ifOperStatus is up(1). b. There are no interfaces associated with the VRF.")


class _CvVrfRouteDistProt_Type(Bits):
    """Custom type cvVrfRouteDistProt based on Bits"""
    namedValues = NamedValues(
        *(("none", 0),
          ("other", 1),
          ("ospf", 2),
          ("rip", 3),
          ("isis", 4),
          ("eigrp", 5),
          ("bgp", 6))
    )

_CvVrfRouteDistProt_Type.__name__ = "Bits"
_CvVrfRouteDistProt_Object = MibTableColumn
cvVrfRouteDistProt = _CvVrfRouteDistProt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 1, 1, 1, 5),
    _CvVrfRouteDistProt_Type()
)
cvVrfRouteDistProt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvVrfRouteDistProt.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfRouteDistProt.setDescription("Denotes the route distribution protocol enabled in this VRF. Note that more than one routing protocol may be enabled at the same time.")
_CvVrfStorageType_Type = StorageType
_CvVrfStorageType_Object = MibTableColumn
cvVrfStorageType = _CvVrfStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 1, 1, 1, 6),
    _CvVrfStorageType_Type()
)
cvVrfStorageType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvVrfStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfStorageType.setDescription("The storage type for this entry.")
_CvVrfRowStatus_Type = RowStatus
_CvVrfRowStatus_Object = MibTableColumn
cvVrfRowStatus = _CvVrfRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 1, 1, 1, 7),
    _CvVrfRowStatus_Type()
)
cvVrfRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvVrfRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfRowStatus.setDescription("This object is used to create, modify, and/or delete a row in this table.")
_CvVrfListTable_Object = MibTable
cvVrfListTable = _CvVrfListTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cvVrfListTable.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfListTable.setDescription("This table contains the entries representing the VRFs in a VRF List.")
_CvVrfListEntry_Object = MibTableRow
cvVrfListEntry = _CvVrfListEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 1, 2, 1)
)
cvVrfListEntry.setIndexNames(
    (0, "CISCO-VRF-MIB", "cvVrfListName"),
    (0, "CISCO-VRF-MIB", "cvVrfListVindex"),
)
if mibBuilder.loadTexts:
    cvVrfListEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfListEntry.setDescription("An entry in this table represents a VRF in a VRF list. A VRF list is a collection of VRFs grouped together. The list defined here can be associated to a vNET trunk interface, which would then act as a trunk carrying traffic for all VRFs in the VRF list. An example of a VRF List - list1.1 = Vrf_Finance list1.2 = Vrf_HR")


class _CvVrfListName_Type(SnmpAdminString):
    """Custom type cvVrfListName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CvVrfListName_Type.__name__ = "SnmpAdminString"
_CvVrfListName_Object = MibTableColumn
cvVrfListName = _CvVrfListName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 1, 2, 1, 1),
    _CvVrfListName_Type()
)
cvVrfListName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvVrfListName.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfListName.setDescription("The human-readable name of the VRF List. This name uniquely identifies the VRF List in the system.")


class _CvVrfListVindex_Type(Unsigned32):
    """Custom type cvVrfListVindex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CvVrfListVindex_Type.__name__ = "Unsigned32"
_CvVrfListVindex_Object = MibTableColumn
cvVrfListVindex = _CvVrfListVindex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 1, 2, 1, 2),
    _CvVrfListVindex_Type()
)
cvVrfListVindex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvVrfListVindex.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfListVindex.setDescription("This index uniquely identifies a VRF within the VRF list.")


class _CvVrfListVrfIndex_Type(Unsigned32):
    """Custom type cvVrfListVrfIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CvVrfListVrfIndex_Type.__name__ = "Unsigned32"
_CvVrfListVrfIndex_Object = MibTableColumn
cvVrfListVrfIndex = _CvVrfListVrfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 1, 2, 1, 3),
    _CvVrfListVrfIndex_Type()
)
cvVrfListVrfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvVrfListVrfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfListVrfIndex.setDescription("This object indicates the associated VRF in the cvVrfTable. The value of this object is index value (cvVrfIndex) of cvVrfTable. The value of this object cannot be modified when the entry is in active(1) state.")
_CvVrfListStorageType_Type = StorageType
_CvVrfListStorageType_Object = MibTableColumn
cvVrfListStorageType = _CvVrfListStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 1, 2, 1, 4),
    _CvVrfListStorageType_Type()
)
cvVrfListStorageType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvVrfListStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfListStorageType.setDescription("The storage type for this entry.")
_CvVrfListRowStatus_Type = RowStatus
_CvVrfListRowStatus_Object = MibTableColumn
cvVrfListRowStatus = _CvVrfListRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 1, 2, 1, 5),
    _CvVrfListRowStatus_Type()
)
cvVrfListRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvVrfListRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfListRowStatus.setDescription("This object is used to create, modify, and/or delete a row in this table.")
_CvInterface_ObjectIdentity = ObjectIdentity
cvInterface = _CvInterface_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 2)
)
_CvVrfInterfaceTable_Object = MibTable
cvVrfInterfaceTable = _CvVrfInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cvVrfInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfInterfaceTable.setDescription("This table contains the entries representing the interfaces associated with a VRF instance.")
_CvVrfInterfaceEntry_Object = MibTableRow
cvVrfInterfaceEntry = _CvVrfInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 2, 1, 1)
)
cvVrfInterfaceEntry.setIndexNames(
    (0, "CISCO-VRF-MIB", "cvVrfIndex"),
    (0, "CISCO-VRF-MIB", "cvVrfInterfaceIndex"),
)
if mibBuilder.loadTexts:
    cvVrfInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfInterfaceEntry.setDescription("An entry in this table represents an interface to which a VRF is associated. A VRF can be associated to multiple interfaces. There will be one entry per interface for each VRF instance in this table.")


class _CvVrfInterfaceIndex_Type(InterfaceIndex):
    """Custom type cvVrfInterfaceIndex based on InterfaceIndex"""
    subtypeSpec = InterfaceIndex.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvVrfInterfaceIndex_Type.__name__ = "InterfaceIndex"
_CvVrfInterfaceIndex_Object = MibTableColumn
cvVrfInterfaceIndex = _CvVrfInterfaceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 2, 1, 1, 1),
    _CvVrfInterfaceIndex_Type()
)
cvVrfInterfaceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvVrfInterfaceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfInterfaceIndex.setDescription("This is a unique index for an entry in this table. A non-zero index for an entry indicates the ifIndex for the corresponding interface entry in the ifTable. Note that this table does not necessarily correspond one-to-one with all entries in the Interface MIB.")
_CvVrfInterfaceType_Type = CvVrfIfType
_CvVrfInterfaceType_Object = MibTableColumn
cvVrfInterfaceType = _CvVrfInterfaceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 2, 1, 1, 2),
    _CvVrfInterfaceType_Type()
)
cvVrfInterfaceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvVrfInterfaceType.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfInterfaceType.setDescription("The VRF type of this interface. The type of the interface is determined based on the VRF associated with this interface. If the VRF is not tagged with vnet tag then the type will be vrfEdge. If the VRF is tagged with vnet tag then it will become vnetEdge. For vNETTrunkSI, the sub-interface in question is automatically created for a VRF when trunking is enabled on the main interface.")


class _CvVrfInterfaceVnetTagOverride_Type(CvVnetTagOrZero):
    """Custom type cvVrfInterfaceVnetTagOverride based on CvVnetTagOrZero"""
    defaultValue = 0

    subtypeSpec = CvVnetTagOrZero.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(2, 4094),
    )


_CvVrfInterfaceVnetTagOverride_Type.__name__ = "CvVnetTagOrZero"
_CvVrfInterfaceVnetTagOverride_Object = MibTableColumn
cvVrfInterfaceVnetTagOverride = _CvVrfInterfaceVnetTagOverride_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 2, 1, 1, 3),
    _CvVrfInterfaceVnetTagOverride_Type()
)
cvVrfInterfaceVnetTagOverride.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvVrfInterfaceVnetTagOverride.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfInterfaceVnetTagOverride.setDescription("This object can be used to over-ride the vNET tag assigned to the VRF traffic going through this interface. This object is applicable only if the cvVrfInterfaceType of this interface has a value of vNETTrunkSI(1). By default the tagged traffic will use the value denoted by cvVrfVnetTag of this VRF. In which case this object will have a value of zero(0). A set with a value of zero(0) will revert the tag assignment behaviour to default behaviour mentioned above.")
_CvVrfInterfaceStorageType_Type = StorageType
_CvVrfInterfaceStorageType_Object = MibTableColumn
cvVrfInterfaceStorageType = _CvVrfInterfaceStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 2, 1, 1, 4),
    _CvVrfInterfaceStorageType_Type()
)
cvVrfInterfaceStorageType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvVrfInterfaceStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfInterfaceStorageType.setDescription("The storage type for this entry.")
_CvVrfInterfaceRowStatus_Type = RowStatus
_CvVrfInterfaceRowStatus_Object = MibTableColumn
cvVrfInterfaceRowStatus = _CvVrfInterfaceRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 2, 1, 1, 5),
    _CvVrfInterfaceRowStatus_Type()
)
cvVrfInterfaceRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvVrfInterfaceRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfInterfaceRowStatus.setDescription("This object is used to create, modify, and/or delete a row in this table. When a row is created in this table the VRF is associated to an interface. When a row is deleted from this table the VRF is dis-associated from the interface.")
_CvInterfaceTable_Object = MibTable
cvInterfaceTable = _CvInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cvInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    cvInterfaceTable.setDescription("This table contains entries representing the interfaces on which the vNET trunking can be enabled.")
_CvInterfaceEntry_Object = MibTableRow
cvInterfaceEntry = _CvInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 2, 2, 1)
)
cvInterfaceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cvInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvInterfaceEntry.setDescription("An entry in this table represents an interface on which the vNET trunking can be enabled. When an interface is enabled for vNET trunking, it will carry the traffic for the VRFs which are tagged with the vNET tag.")


class _CvInterfaceVnetTrunkEnabled_Type(TruthValue):
    """Custom type cvInterfaceVnetTrunkEnabled based on TruthValue"""
    defaultValue = 2


_CvInterfaceVnetTrunkEnabled_Type.__name__ = "TruthValue"
_CvInterfaceVnetTrunkEnabled_Object = MibTableColumn
cvInterfaceVnetTrunkEnabled = _CvInterfaceVnetTrunkEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 2, 2, 1, 1),
    _CvInterfaceVnetTrunkEnabled_Type()
)
cvInterfaceVnetTrunkEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvInterfaceVnetTrunkEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cvInterfaceVnetTrunkEnabled.setDescription("This object represents the vNET trunking status for this interface. When enabled for vNET trunking the interface will carry traffic of all vNETs in the device.")


class _CvInterfaceVnetVrfList_Type(SnmpAdminString):
    """Custom type cvInterfaceVnetVrfList based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(1, 32),
    )


_CvInterfaceVnetVrfList_Type.__name__ = "SnmpAdminString"
_CvInterfaceVnetVrfList_Object = MibTableColumn
cvInterfaceVnetVrfList = _CvInterfaceVnetVrfList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 2, 2, 1, 2),
    _CvInterfaceVnetVrfList_Type()
)
cvInterfaceVnetVrfList.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvInterfaceVnetVrfList.setStatus("current")
if mibBuilder.loadTexts:
    cvInterfaceVnetVrfList.setDescription("The name of the VRF List associated with this interface. A non-zero length string represent a list of vNET tagged VRFs, whose traffic will be forwarded through this interface. A zero length string denotes that the traffic for all the vNET tagged VRFs will be forwarded through this interface.")
_CvNotifCntl_ObjectIdentity = ObjectIdentity
cvNotifCntl = _CvNotifCntl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 3)
)


class _CvVrfIfNotifEnable_Type(TruthValue):
    """Custom type cvVrfIfNotifEnable based on TruthValue"""
    defaultValue = 2


_CvVrfIfNotifEnable_Type.__name__ = "TruthValue"
_CvVrfIfNotifEnable_Object = MibScalar
cvVrfIfNotifEnable = _CvVrfIfNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 3, 1),
    _CvVrfIfNotifEnable_Type()
)
cvVrfIfNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvVrfIfNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cvVrfIfNotifEnable.setDescription("This object indicates whether the device should generate notifications related to VRF Interface status change.")


class _CvVnetTrunkNotifEnable_Type(TruthValue):
    """Custom type cvVnetTrunkNotifEnable based on TruthValue"""
    defaultValue = 2


_CvVnetTrunkNotifEnable_Type.__name__ = "TruthValue"
_CvVnetTrunkNotifEnable_Object = MibScalar
cvVnetTrunkNotifEnable = _CvVnetTrunkNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 1, 3, 2),
    _CvVnetTrunkNotifEnable_Type()
)
cvVnetTrunkNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvVnetTrunkNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cvVnetTrunkNotifEnable.setDescription("This object indicates whether the device should generate notifications related to vNET Trunk Interface status change.")
_CiscoVrfMIBConform_ObjectIdentity = ObjectIdentity
ciscoVrfMIBConform = _CiscoVrfMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 2)
)
_CvMIBGroups_ObjectIdentity = ObjectIdentity
cvMIBGroups = _CvMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 2, 1)
)
_CvMIBCompliances_ObjectIdentity = ObjectIdentity
cvMIBCompliances = _CvMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 2, 2)
)

# Managed Objects groups

cvMIBVrfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 2, 1, 1)
)
cvMIBVrfGroup.setObjects(
      *(("CISCO-VRF-MIB", "cvVrfOperStatus"),
        ("CISCO-VRF-MIB", "cvVrfStorageType"),
        ("CISCO-VRF-MIB", "cvVrfRowStatus"),
        ("CISCO-VRF-MIB", "cvVrfRouteDistProt"),
        ("CISCO-VRF-MIB", "cvVrfInterfaceType"),
        ("CISCO-VRF-MIB", "cvVrfInterfaceStorageType"),
        ("CISCO-VRF-MIB", "cvVrfInterfaceRowStatus"),
        ("CISCO-VRF-MIB", "cvVrfIfNotifEnable"),
        ("CISCO-VRF-MIB", "cvVrfName"))
)
if mibBuilder.loadTexts:
    cvMIBVrfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvMIBVrfGroup.setDescription("Collection of objects needed for VRF and VRF-Lite management.")

cvMIBVnetGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 2, 1, 3)
)
cvMIBVnetGroup.setObjects(
      *(("CISCO-VRF-MIB", "cvVrfVnetTag"),
        ("CISCO-VRF-MIB", "cvVrfListVrfIndex"),
        ("CISCO-VRF-MIB", "cvVrfListStorageType"),
        ("CISCO-VRF-MIB", "cvVrfListRowStatus"),
        ("CISCO-VRF-MIB", "cvVrfInterfaceVnetTagOverride"),
        ("CISCO-VRF-MIB", "cvInterfaceVnetTrunkEnabled"),
        ("CISCO-VRF-MIB", "cvInterfaceVnetVrfList"),
        ("CISCO-VRF-MIB", "cvVnetTrunkNotifEnable"))
)
if mibBuilder.loadTexts:
    cvMIBVnetGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvMIBVnetGroup.setDescription("Collection of objects needed for vNET management.")


# Notification objects

cvVrfIfUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 0, 1)
)
cvVrfIfUp.setObjects(
      *(("IF-MIB", "ifName"),
        ("CISCO-VRF-MIB", "cvVrfName"),
        ("CISCO-VRF-MIB", "cvVrfOperStatus"))
)
if mibBuilder.loadTexts:
    cvVrfIfUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvVrfIfUp.setDescription("This notification is generated when: a. The ifOperStatus of an interface associated with a VRF changes to the up(1) state. b. When an interface with ifOperStatus = up(1) is associated with a VRF. The interface is identified by ifName and the VRF is identified by cvVrfName varbinds respectively.")

cvVrfIfDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 0, 2)
)
cvVrfIfDown.setObjects(
      *(("IF-MIB", "ifName"),
        ("CISCO-VRF-MIB", "cvVrfName"),
        ("CISCO-VRF-MIB", "cvVrfOperStatus"))
)
if mibBuilder.loadTexts:
    cvVrfIfDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvVrfIfDown.setDescription("This notification is generated when: a. The ifOperStatus of an interface associated with a VRF changes to the down(2) state. b. When an interface with ifOperStatus = up(1) state is disassociated with a VRF. The interface is identified by ifName and the VRF is identified by cvVrfName varbinds respectively. If all the interfaces associated with the VRF are in down(2) state or if there are no more interfaces associated with the VRF, then the cvVrfOperStatus will have a value of down(2).")

cvVnetTrunkUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 0, 3)
)
cvVnetTrunkUp.setObjects(
    ("IF-MIB", "ifName")
)
if mibBuilder.loadTexts:
    cvVnetTrunkUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvVnetTrunkUp.setDescription("This notification is generated when the ifOperStatus of a vNET trunk interface changes to the up(1) state. The interface is identified by ifName varbind. The notification will be generated for only those interfaces for which the cvInterfaceVnetTrunkEnabled object has a value of True(1).")

cvVnetTrunkDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 0, 4)
)
cvVnetTrunkDown.setObjects(
    ("IF-MIB", "ifName")
)
if mibBuilder.loadTexts:
    cvVnetTrunkDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvVnetTrunkDown.setDescription("This notification is generated when the ifOperStatus of a vNET trunk interface changes to the down(2) state. The interface is identified by ifName varbind. The notification will be generated for only those interfaces for which the cvInterfaceVnetTrunkEnabled object has a value of True(1).")


# Notifications groups

cvMIBVrfNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 2, 1, 2)
)
cvMIBVrfNotifGroup.setObjects(
      *(("CISCO-VRF-MIB", "cvVrfIfUp"),
        ("CISCO-VRF-MIB", "cvVrfIfDown"))
)
if mibBuilder.loadTexts:
    cvMIBVrfNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvMIBVrfNotifGroup.setDescription("Collection of VRF notifications.")

cvMIBVnetNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 2, 1, 4)
)
cvMIBVnetNotifGroup.setObjects(
      *(("CISCO-VRF-MIB", "cvVnetTrunkUp"),
        ("CISCO-VRF-MIB", "cvVnetTrunkDown"))
)
if mibBuilder.loadTexts:
    cvMIBVnetNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvMIBVnetNotifGroup.setDescription("Collection of VRF and vNET notifications.")


# Agent capabilities


# Module compliance

cvMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 711, 2, 2, 1)
)
cvMIBCompliance.setObjects(
      *(("CISCO-VRF-MIB", "cvMIBVrfGroup"),
        ("CISCO-VRF-MIB", "cvMIBVrfNotifGroup"),
        ("CISCO-VRF-MIB", "cvMIBVnetGroup"),
        ("CISCO-VRF-MIB", "cvMIBVnetNotifGroup"))
)
if mibBuilder.loadTexts:
    cvMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvMIBCompliance.setDescription("The compliance statement for SNMP Agents which implement this MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VRF-MIB",
    **{"CvVrfIfType": CvVrfIfType,
       "CvVnetTagOrZero": CvVnetTagOrZero,
       "ciscoVrfMIB": ciscoVrfMIB,
       "ciscoVrfMIBNotifs": ciscoVrfMIBNotifs,
       "cvVrfIfUp": cvVrfIfUp,
       "cvVrfIfDown": cvVrfIfDown,
       "cvVnetTrunkUp": cvVnetTrunkUp,
       "cvVnetTrunkDown": cvVnetTrunkDown,
       "ciscoVrfMIBObjects": ciscoVrfMIBObjects,
       "cvVrf": cvVrf,
       "cvVrfTable": cvVrfTable,
       "cvVrfEntry": cvVrfEntry,
       "cvVrfIndex": cvVrfIndex,
       "cvVrfName": cvVrfName,
       "cvVrfVnetTag": cvVrfVnetTag,
       "cvVrfOperStatus": cvVrfOperStatus,
       "cvVrfRouteDistProt": cvVrfRouteDistProt,
       "cvVrfStorageType": cvVrfStorageType,
       "cvVrfRowStatus": cvVrfRowStatus,
       "cvVrfListTable": cvVrfListTable,
       "cvVrfListEntry": cvVrfListEntry,
       "cvVrfListName": cvVrfListName,
       "cvVrfListVindex": cvVrfListVindex,
       "cvVrfListVrfIndex": cvVrfListVrfIndex,
       "cvVrfListStorageType": cvVrfListStorageType,
       "cvVrfListRowStatus": cvVrfListRowStatus,
       "cvInterface": cvInterface,
       "cvVrfInterfaceTable": cvVrfInterfaceTable,
       "cvVrfInterfaceEntry": cvVrfInterfaceEntry,
       "cvVrfInterfaceIndex": cvVrfInterfaceIndex,
       "cvVrfInterfaceType": cvVrfInterfaceType,
       "cvVrfInterfaceVnetTagOverride": cvVrfInterfaceVnetTagOverride,
       "cvVrfInterfaceStorageType": cvVrfInterfaceStorageType,
       "cvVrfInterfaceRowStatus": cvVrfInterfaceRowStatus,
       "cvInterfaceTable": cvInterfaceTable,
       "cvInterfaceEntry": cvInterfaceEntry,
       "cvInterfaceVnetTrunkEnabled": cvInterfaceVnetTrunkEnabled,
       "cvInterfaceVnetVrfList": cvInterfaceVnetVrfList,
       "cvNotifCntl": cvNotifCntl,
       "cvVrfIfNotifEnable": cvVrfIfNotifEnable,
       "cvVnetTrunkNotifEnable": cvVnetTrunkNotifEnable,
       "ciscoVrfMIBConform": ciscoVrfMIBConform,
       "cvMIBGroups": cvMIBGroups,
       "cvMIBVrfGroup": cvMIBVrfGroup,
       "cvMIBVrfNotifGroup": cvMIBVrfNotifGroup,
       "cvMIBVnetGroup": cvMIBVnetGroup,
       "cvMIBVnetNotifGroup": cvMIBVnetNotifGroup,
       "cvMIBCompliances": cvMIBCompliances,
       "cvMIBCompliance": cvMIBCompliance}
)
