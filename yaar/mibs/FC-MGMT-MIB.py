# SNMP MIB module (FC-MGMT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\FC-MGMT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:29:52 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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
 iso,
 transmission) = mibBuilder.importSymbols(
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
    "iso",
    "transmission")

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

fcMgmtMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 10, 56)
)
if mibBuilder.loadTexts:
    fcMgmtMIB.setRevisions(
        ("2005-04-26 00:00",)
    )
if mibBuilder.loadTexts:
    fcMgmtMIB.setLastUpdated("200504260000Z")
if mibBuilder.loadTexts:
    fcMgmtMIB.setOrganization("IETF IPS (IP-Storage) Working Group")
if mibBuilder.loadTexts:
    fcMgmtMIB.setContactInfo(" Keith McCloghrie Cisco Systems, Inc. Tel: +1 408 526-5260 E-mail: kzm@cisco.com Postal: 170 West Tasman Drive San Jose, CA USA 95134 ")
if mibBuilder.loadTexts:
    fcMgmtMIB.setDescription("This module defines management information specific to Fibre Channel-attached devices. Copyright (C) The Internet Society (2005). This version of this MIB module is part of RFC 4044; see the RFC itself for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



class FcNameIdOrZero(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(8, 8),
        ValueSizeConstraint(16, 16),
    )

    if mibBuilder.loadTexts:
        description = "The World Wide Name (WWN) associated with a Fibre Channel (FC) entity. WWNs were initially defined as 64-bits in length. The latest definition (for future use) is 128-bits long. The zero-length string value is used in circumstances in which the WWN is unassigned/unknown."


class FcAddressIdOrZero(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(3, 3),
    )

    if mibBuilder.loadTexts:
        description = "A Fibre Channel Address ID, a 24-bit value unique within the address space of a Fabric. The zero-length string value is used in circumstances in which the WWN is unassigned/unknown."


class FcDomainIdOrZero(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 239),
    )

    if mibBuilder.loadTexts:
        description = "The Domain Id (of an FC switch), or zero if the no Domain Id has been assigned."


class FcPortType(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "The type of a Fibre Channel port, as indicated by the use of the appropriate value assigned by IANA."
    if mibBuilder.loadTexts:
        reference = "The IANA-maintained registry for Fibre Channel port types (http://www.iana.org/)."


class FcClasses(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("classF", 0),
          ("class1", 1),
          ("class2", 2),
          ("class3", 3),
          ("class4", 4),
          ("class5", 5),
          ("class6", 6))
    )
    if mibBuilder.loadTexts:
        description = "A set of Fibre Channel classes of service."
    if mibBuilder.loadTexts:
        reference = "Classes of service are described in FC-FS Section 13."


class FcBbCredit(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32767),
    )

    if mibBuilder.loadTexts:
        description = "The buffer-to-buffer credit of an FC port."


class FcBbCreditModel(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("regular", 1),
          ("alternate", 2))
    )

    if mibBuilder.loadTexts:
        description = "The buffer-to-buffer credit model of an Fx_Port."


class FcDataFieldSize(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(128, 2112),
    )

    if mibBuilder.loadTexts:
        description = "The Receive Data Field Size associated with an FC port."


class FcUnitFunctions(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("other", 0),
          ("hub", 1),
          ("switch", 2),
          ("bridge", 3),
          ("gateway", 4),
          ("host", 5),
          ("storageSubsys", 6),
          ("storageAccessDev", 7),
          ("nas", 8),
          ("wdmux", 9),
          ("storageDevice", 10))
    )
    if mibBuilder.loadTexts:
        description = "A set of functions that a Fibre Channel Interconnect Element or Platform might perform. A value with no bits set indicates the function(s) are unknown. The individual bits have the following meanings: other - none of the following. hub - a device that interconnects L_Ports, but does not operate as an FL_Port. switch - a fabric element conforming to the Fibre Channel switch fabric set of standards (e.g., [FC-SW-3]). bridge - a device that encapsulates Fibre Channel frames within another protocol (e.g., [FC-BB], FC-BB-2). gateway - a device that converts an FC-4 to another protocol (e.g., FCP to iSCSI). host - a computer system that provides end users with services such as computation and storage access. storageSubsys - an integrated collection of storage controllers, storage devices, and necessary software that provides storage services to one or more hosts. storageAccessDev - a device that provides storage management and access for heterogeneous hosts and heterogeneous devices (e.g., medium changer). nas - a device that connects to a network and provides file access services. wdmux - a device that modulates/demodulates each of several data streams (e.g., Fibre Channel protocol data streams) onto/from a different part of the light spectrum in an optical fiber. storageDevice - a disk/tape/etc. device (without the controller and/or software required for it to be a 'storageSubsys')."


# MIB Managed Objects in the order of their OIDs

_FcmgmtObjects_ObjectIdentity = ObjectIdentity
fcmgmtObjects = _FcmgmtObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 56, 1)
)
_FcmInstanceTable_Object = MibTable
fcmInstanceTable = _FcmInstanceTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 1)
)
if mibBuilder.loadTexts:
    fcmInstanceTable.setStatus("current")
if mibBuilder.loadTexts:
    fcmInstanceTable.setDescription("Information about the local Fibre Channel management instances.")
_FcmInstanceEntry_Object = MibTableRow
fcmInstanceEntry = _FcmInstanceEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 1, 1)
)
fcmInstanceEntry.setIndexNames(
    (0, "FC-MGMT-MIB", "fcmInstanceIndex"),
)
if mibBuilder.loadTexts:
    fcmInstanceEntry.setStatus("current")
if mibBuilder.loadTexts:
    fcmInstanceEntry.setDescription("A list of attributes for a particular local Fibre Channel management instance.")


class _FcmInstanceIndex_Type(Unsigned32):
    """Custom type fcmInstanceIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_FcmInstanceIndex_Type.__name__ = "Unsigned32"
_FcmInstanceIndex_Object = MibTableColumn
fcmInstanceIndex = _FcmInstanceIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 1, 1, 1),
    _FcmInstanceIndex_Type()
)
fcmInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    fcmInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    fcmInstanceIndex.setDescription("An arbitrary integer value that uniquely identifies this instance amongst all local Fibre Channel management instances. It is mandatory to keep this value constant between restarts of the agent, and to make every possible effort to keep it constant across restarts (but note, it is unrealistic to expect it to remain constant across all re-configurations of the local system, e.g., across the replacement of all non- volatile storage).")
_FcmInstanceWwn_Type = FcNameIdOrZero
_FcmInstanceWwn_Object = MibTableColumn
fcmInstanceWwn = _FcmInstanceWwn_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 1, 1, 2),
    _FcmInstanceWwn_Type()
)
fcmInstanceWwn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmInstanceWwn.setStatus("current")
if mibBuilder.loadTexts:
    fcmInstanceWwn.setDescription("If the instance has one (or more) WWN(s), then this object contains that (or one of those) WWN(s). If the instance does not have a WWN associated with it, then this object contains the zero-length string.")
_FcmInstanceFunctions_Type = FcUnitFunctions
_FcmInstanceFunctions_Object = MibTableColumn
fcmInstanceFunctions = _FcmInstanceFunctions_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 1, 1, 3),
    _FcmInstanceFunctions_Type()
)
fcmInstanceFunctions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmInstanceFunctions.setStatus("current")
if mibBuilder.loadTexts:
    fcmInstanceFunctions.setDescription("One (or more) Fibre Channel unit functions being performed by this instance.")


class _FcmInstancePhysicalIndex_Type(Integer32):
    """Custom type fcmInstancePhysicalIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_FcmInstancePhysicalIndex_Type.__name__ = "Integer32"
_FcmInstancePhysicalIndex_Object = MibTableColumn
fcmInstancePhysicalIndex = _FcmInstancePhysicalIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 1, 1, 4),
    _FcmInstancePhysicalIndex_Type()
)
fcmInstancePhysicalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmInstancePhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    fcmInstancePhysicalIndex.setReference("entPhysicalIndex is defined in the Entity MIB, RFC 2737.")
if mibBuilder.loadTexts:
    fcmInstancePhysicalIndex.setDescription("If this management instance corresponds to a physical component (or to a hierarchy of physical components) identified by the Entity-MIB, then this object's value is the value of the entPhysicalIndex of that component (or of the component at the root of that hierarchy). If there is no correspondence to a physical component (or no component that has an entPhysicalIndex value), then the value of this object is zero.")


class _FcmInstanceSoftwareIndex_Type(Integer32):
    """Custom type fcmInstanceSoftwareIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_FcmInstanceSoftwareIndex_Type.__name__ = "Integer32"
_FcmInstanceSoftwareIndex_Object = MibTableColumn
fcmInstanceSoftwareIndex = _FcmInstanceSoftwareIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 1, 1, 5),
    _FcmInstanceSoftwareIndex_Type()
)
fcmInstanceSoftwareIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmInstanceSoftwareIndex.setStatus("current")
if mibBuilder.loadTexts:
    fcmInstanceSoftwareIndex.setReference("hrSWInstalledIndex is defined in the Host Resources MIB, RFC 2790")
if mibBuilder.loadTexts:
    fcmInstanceSoftwareIndex.setDescription("If this management instance corresponds to an installed software module identified in the Host Resources MIB, then this object's value is the value of the hrSWInstalledIndex of that module. If there is no correspondence to an installed software module (or no module that has a hrSWInstalledIndex value), then the value of this object is zero.")


class _FcmInstanceStatus_Type(Integer32):
    """Custom type fcmInstanceStatus based on Integer32"""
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
        *(("unknown", 1),
          ("ok", 2),
          ("warning", 3),
          ("failed", 4))
    )


_FcmInstanceStatus_Type.__name__ = "Integer32"
_FcmInstanceStatus_Object = MibTableColumn
fcmInstanceStatus = _FcmInstanceStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 1, 1, 6),
    _FcmInstanceStatus_Type()
)
fcmInstanceStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmInstanceStatus.setStatus("current")
if mibBuilder.loadTexts:
    fcmInstanceStatus.setDescription("Overall status of the Fibre Channel entity/entities managed by this management instance. The value should reflect the most serious status of such entities.")


class _FcmInstanceTextName_Type(SnmpAdminString):
    """Custom type fcmInstanceTextName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 79),
    )


_FcmInstanceTextName_Type.__name__ = "SnmpAdminString"
_FcmInstanceTextName_Object = MibTableColumn
fcmInstanceTextName = _FcmInstanceTextName_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 1, 1, 7),
    _FcmInstanceTextName_Type()
)
fcmInstanceTextName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    fcmInstanceTextName.setStatus("current")
if mibBuilder.loadTexts:
    fcmInstanceTextName.setDescription("A textual name for this management instance and the Fibre Channel entity/entities that it is managing.")
_FcmInstanceDescr_Type = SnmpAdminString
_FcmInstanceDescr_Object = MibTableColumn
fcmInstanceDescr = _FcmInstanceDescr_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 1, 1, 8),
    _FcmInstanceDescr_Type()
)
fcmInstanceDescr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    fcmInstanceDescr.setStatus("current")
if mibBuilder.loadTexts:
    fcmInstanceDescr.setDescription("A textual description of this management instance and the Fibre Channel entity/entities that it is managing.")
_FcmInstanceFabricId_Type = FcNameIdOrZero
_FcmInstanceFabricId_Object = MibTableColumn
fcmInstanceFabricId = _FcmInstanceFabricId_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 1, 1, 9),
    _FcmInstanceFabricId_Type()
)
fcmInstanceFabricId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmInstanceFabricId.setStatus("current")
if mibBuilder.loadTexts:
    fcmInstanceFabricId.setDescription("The globally unique Fabric Identifier that identifies the fabric to which the Fibre Channel entity/entities managed by this management instance are connected, or, of which they are a part. This is typically the Node WWN of the principal switch of a Fibre Channel fabric. The zero-length string indicates that the fabric identifier is unknown (or not applicable). In the event that the Fibre Channel entity/entities managed by this management instance is/are connected to multiple fabrics, then this object records the first (known) one.")
_FcmSwitchTable_Object = MibTable
fcmSwitchTable = _FcmSwitchTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 2)
)
if mibBuilder.loadTexts:
    fcmSwitchTable.setStatus("current")
if mibBuilder.loadTexts:
    fcmSwitchTable.setDescription("A table of information about Fibre Channel switches that are managed by Fibre Channel management instances. Each Fibre Channel management instance can manage one or more Fibre Channel switches.")
_FcmSwitchEntry_Object = MibTableRow
fcmSwitchEntry = _FcmSwitchEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 2, 1)
)
fcmSwitchEntry.setIndexNames(
    (0, "FC-MGMT-MIB", "fcmInstanceIndex"),
    (0, "FC-MGMT-MIB", "fcmSwitchIndex"),
)
if mibBuilder.loadTexts:
    fcmSwitchEntry.setStatus("current")
if mibBuilder.loadTexts:
    fcmSwitchEntry.setDescription("Information about a particular Fibre Channel switch that is managed by the management instance given by fcmInstanceIndex.")


class _FcmSwitchIndex_Type(Unsigned32):
    """Custom type fcmSwitchIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_FcmSwitchIndex_Type.__name__ = "Unsigned32"
_FcmSwitchIndex_Object = MibTableColumn
fcmSwitchIndex = _FcmSwitchIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 2, 1, 1),
    _FcmSwitchIndex_Type()
)
fcmSwitchIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    fcmSwitchIndex.setStatus("current")
if mibBuilder.loadTexts:
    fcmSwitchIndex.setDescription("An arbitrary integer that uniquely identifies a Fibre Channel switch amongst those managed by one Fibre Channel management instance. It is mandatory to keep this value constant between restarts of the agent, and to make every possible effort to keep it constant across restarts.")
_FcmSwitchDomainId_Type = FcDomainIdOrZero
_FcmSwitchDomainId_Object = MibTableColumn
fcmSwitchDomainId = _FcmSwitchDomainId_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 2, 1, 2),
    _FcmSwitchDomainId_Type()
)
fcmSwitchDomainId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    fcmSwitchDomainId.setStatus("current")
if mibBuilder.loadTexts:
    fcmSwitchDomainId.setDescription("The Domain Id of this switch. A value of zero indicates that a switch has not (yet) been assigned a Domain Id.")
_FcmSwitchPrincipal_Type = TruthValue
_FcmSwitchPrincipal_Object = MibTableColumn
fcmSwitchPrincipal = _FcmSwitchPrincipal_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 2, 1, 3),
    _FcmSwitchPrincipal_Type()
)
fcmSwitchPrincipal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmSwitchPrincipal.setStatus("current")
if mibBuilder.loadTexts:
    fcmSwitchPrincipal.setDescription("An indication of whether this switch is the principal switch within its fabric.")
_FcmSwitchWWN_Type = FcNameIdOrZero
_FcmSwitchWWN_Object = MibTableColumn
fcmSwitchWWN = _FcmSwitchWWN_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 2, 1, 4),
    _FcmSwitchWWN_Type()
)
fcmSwitchWWN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmSwitchWWN.setStatus("current")
if mibBuilder.loadTexts:
    fcmSwitchWWN.setDescription("The World Wide Name of this switch.")
_FcmPortTable_Object = MibTable
fcmPortTable = _FcmPortTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 3)
)
if mibBuilder.loadTexts:
    fcmPortTable.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortTable.setReference("RFC 2863, The Interfaces Group MIB, June 2000.")
if mibBuilder.loadTexts:
    fcmPortTable.setDescription("Information about Fibre Channel ports. Each Fibre Channel port is represented by one entry in the IF-MIB's ifTable.")
_FcmPortEntry_Object = MibTableRow
fcmPortEntry = _FcmPortEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 3, 1)
)
fcmPortEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    fcmPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortEntry.setDescription("Each entry contains information about a specific port.")


class _FcmPortInstanceIndex_Type(Unsigned32):
    """Custom type fcmPortInstanceIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_FcmPortInstanceIndex_Type.__name__ = "Unsigned32"
_FcmPortInstanceIndex_Object = MibTableColumn
fcmPortInstanceIndex = _FcmPortInstanceIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 3, 1, 1),
    _FcmPortInstanceIndex_Type()
)
fcmPortInstanceIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortInstanceIndex.setDescription("The value of fcmInstanceIndex by which the Fibre Channel management instance, which manages this port, is identified in the fcmInstanceTable.")
_FcmPortWwn_Type = FcNameIdOrZero
_FcmPortWwn_Object = MibTableColumn
fcmPortWwn = _FcmPortWwn_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 3, 1, 2),
    _FcmPortWwn_Type()
)
fcmPortWwn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortWwn.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortWwn.setDescription("The World Wide Name of the port, or the zero-length string if the port does not have a WWN.")
_FcmPortNodeWwn_Type = FcNameIdOrZero
_FcmPortNodeWwn_Object = MibTableColumn
fcmPortNodeWwn = _FcmPortNodeWwn_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 3, 1, 3),
    _FcmPortNodeWwn_Type()
)
fcmPortNodeWwn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortNodeWwn.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortNodeWwn.setDescription("The World Wide Name of the Node that contains this port, or the zero-length string if the port does not have a node WWN.")
_FcmPortAdminType_Type = FcPortType
_FcmPortAdminType_Object = MibTableColumn
fcmPortAdminType = _FcmPortAdminType_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 3, 1, 4),
    _FcmPortAdminType_Type()
)
fcmPortAdminType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    fcmPortAdminType.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortAdminType.setDescription("The administratively desired type of this port.")
_FcmPortOperType_Type = FcPortType
_FcmPortOperType_Object = MibTableColumn
fcmPortOperType = _FcmPortOperType_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 3, 1, 5),
    _FcmPortOperType_Type()
)
fcmPortOperType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortOperType.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortOperType.setDescription("The current operational type of this port.")
_FcmPortFcCapClass_Type = FcClasses
_FcmPortFcCapClass_Object = MibTableColumn
fcmPortFcCapClass = _FcmPortFcCapClass_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 3, 1, 6),
    _FcmPortFcCapClass_Type()
)
fcmPortFcCapClass.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortFcCapClass.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortFcCapClass.setDescription("The classes of service capability of this port.")
_FcmPortFcOperClass_Type = FcClasses
_FcmPortFcOperClass_Object = MibTableColumn
fcmPortFcOperClass = _FcmPortFcOperClass_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 3, 1, 7),
    _FcmPortFcOperClass_Type()
)
fcmPortFcOperClass.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortFcOperClass.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortFcOperClass.setDescription("The classes of service that are currently operational on this port. For an FL_Port, this is the union of the classes being supported across all attached NL_Ports.")


class _FcmPortTransmitterType_Type(Integer32):
    """Custom type fcmPortTransmitterType based on Integer32"""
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
        *(("unknown", 1),
          ("other", 2),
          ("shortwave850nm", 3),
          ("longwave1550nm", 4),
          ("longwave1310nm", 5),
          ("electrical", 6))
    )


_FcmPortTransmitterType_Type.__name__ = "Integer32"
_FcmPortTransmitterType_Object = MibTableColumn
fcmPortTransmitterType = _FcmPortTransmitterType_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 3, 1, 8),
    _FcmPortTransmitterType_Type()
)
fcmPortTransmitterType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortTransmitterType.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortTransmitterType.setReference("FC-GS-3, section 6.1.2.2.3")
if mibBuilder.loadTexts:
    fcmPortTransmitterType.setDescription("The technology of the port transceiver.")


class _FcmPortConnectorType_Type(Integer32):
    """Custom type fcmPortConnectorType based on Integer32"""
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
              9)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("other", 2),
          ("gbic", 3),
          ("embedded", 4),
          ("glm", 5),
          ("gbicSerialId", 6),
          ("gbicNoSerialId", 7),
          ("sfpSerialId", 8),
          ("sfpNoSerialId", 9))
    )


_FcmPortConnectorType_Type.__name__ = "Integer32"
_FcmPortConnectorType_Object = MibTableColumn
fcmPortConnectorType = _FcmPortConnectorType_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 3, 1, 9),
    _FcmPortConnectorType_Type()
)
fcmPortConnectorType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortConnectorType.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortConnectorType.setReference("FC-GS-3, section 6.1.2.2.4")
if mibBuilder.loadTexts:
    fcmPortConnectorType.setDescription("The module type of the port connector. This object refers to the hardware implementation of the port. It will be 'embedded' if the hardware equivalent to Gigabit interface card (GBIC) is part of the line card and is unremovable. It will be 'glm' if it's a gigabit link module (GLM). It will be 'gbicSerialId' if the GBIC serial id can be read, else it will be 'gbicNoSerialId'. It will be 'sfpSerialId' if the small form factor (SFP) pluggable GBICs serial id can be read, else it will be 'sfpNoSerialId'.")
_FcmPortSerialNumber_Type = SnmpAdminString
_FcmPortSerialNumber_Object = MibTableColumn
fcmPortSerialNumber = _FcmPortSerialNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 3, 1, 10),
    _FcmPortSerialNumber_Type()
)
fcmPortSerialNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortSerialNumber.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortSerialNumber.setReference("FC-GS-3, section 6.1.2.2.4")
if mibBuilder.loadTexts:
    fcmPortSerialNumber.setDescription("The serial number associated with the port (e.g., for a GBIC). If not applicable, the object's value is a zero- length string.")
_FcmPortPhysicalNumber_Type = Unsigned32
_FcmPortPhysicalNumber_Object = MibTableColumn
fcmPortPhysicalNumber = _FcmPortPhysicalNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 3, 1, 11),
    _FcmPortPhysicalNumber_Type()
)
fcmPortPhysicalNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortPhysicalNumber.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortPhysicalNumber.setReference("FC-GS-3, section 6.1.2.2.5")
if mibBuilder.loadTexts:
    fcmPortPhysicalNumber.setDescription("This is the port's 'Physical Port Number' as defined by GS-3.")


class _FcmPortAdminSpeed_Type(Integer32):
    """Custom type fcmPortAdminSpeed based on Integer32"""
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
        *(("auto", 1),
          ("eighthGbs", 2),
          ("quarterGbs", 3),
          ("halfGbs", 4),
          ("oneGbs", 5),
          ("twoGbs", 6),
          ("fourGbs", 7),
          ("tenGbs", 8))
    )


_FcmPortAdminSpeed_Type.__name__ = "Integer32"
_FcmPortAdminSpeed_Object = MibTableColumn
fcmPortAdminSpeed = _FcmPortAdminSpeed_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 3, 1, 12),
    _FcmPortAdminSpeed_Type()
)
fcmPortAdminSpeed.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    fcmPortAdminSpeed.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortAdminSpeed.setDescription("The speed of the interface: 'auto' - auto-negotiation 'tenGbs' - 10Gbs 'fourGbs' - 4Gbs 'twoGbs' - 2Gbs 'oneGbs' - 1Gbs 'halfGbs' - 500Mbs 'quarterGbs' - 250Mbs 'eighthGbs' - 125Mbs")


class _FcmPortCapProtocols_Type(Bits):
    """Custom type fcmPortCapProtocols based on Bits"""
    namedValues = NamedValues(
        *(("unknown", 0),
          ("loop", 1),
          ("fabric", 2),
          ("scsi", 3),
          ("tcpIp", 4),
          ("vi", 5),
          ("ficon", 6))
    )

_FcmPortCapProtocols_Type.__name__ = "Bits"
_FcmPortCapProtocols_Object = MibTableColumn
fcmPortCapProtocols = _FcmPortCapProtocols_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 3, 1, 13),
    _FcmPortCapProtocols_Type()
)
fcmPortCapProtocols.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortCapProtocols.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortCapProtocols.setDescription("A bit mask specifying the higher level protocols that are capable of running over this port. Note that for generic Fx_Ports, E_Ports, and B_Ports, this object will indicate all protocols.")


class _FcmPortOperProtocols_Type(Bits):
    """Custom type fcmPortOperProtocols based on Bits"""
    namedValues = NamedValues(
        *(("unknown", 0),
          ("loop", 1),
          ("fabric", 2),
          ("scsi", 3),
          ("tcpIp", 4),
          ("vi", 5),
          ("ficon", 6))
    )

_FcmPortOperProtocols_Type.__name__ = "Bits"
_FcmPortOperProtocols_Object = MibTableColumn
fcmPortOperProtocols = _FcmPortOperProtocols_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 3, 1, 14),
    _FcmPortOperProtocols_Type()
)
fcmPortOperProtocols.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortOperProtocols.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortOperProtocols.setDescription("A bit mask specifying the higher level protocols that are currently operational on this port. For Fx_Ports, E_Ports, and B_Ports, this object will typically have the value 'unknown'.")
_FcmPortStatsTable_Object = MibTable
fcmPortStatsTable = _FcmPortStatsTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4)
)
if mibBuilder.loadTexts:
    fcmPortStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortStatsTable.setDescription("A list of statistics for Fibre Channel ports.")
_FcmPortStatsEntry_Object = MibTableRow
fcmPortStatsEntry = _FcmPortStatsEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1)
)
if mibBuilder.loadTexts:
    fcmPortStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortStatsEntry.setReference("The Interfaces Group MIB, RFC 2863, June 2000.")
if mibBuilder.loadTexts:
    fcmPortStatsEntry.setDescription("An entry containing statistics for a Fibre Channel port. If any counter in this table suffers a discontinuity, the value of ifCounterDiscontinuityTime (defined in the IF-MIB) must be updated.")
_FcmPortBBCreditZeros_Type = Counter64
_FcmPortBBCreditZeros_Object = MibTableColumn
fcmPortBBCreditZeros = _FcmPortBBCreditZeros_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 1),
    _FcmPortBBCreditZeros_Type()
)
fcmPortBBCreditZeros.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortBBCreditZeros.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortBBCreditZeros.setDescription("The number of transitions in/out of the buffer-to-buffer credit zero state. The other side is not providing any credit.")
_FcmPortFullInputBuffers_Type = Counter64
_FcmPortFullInputBuffers_Object = MibTableColumn
fcmPortFullInputBuffers = _FcmPortFullInputBuffers_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 2),
    _FcmPortFullInputBuffers_Type()
)
fcmPortFullInputBuffers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortFullInputBuffers.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortFullInputBuffers.setDescription("The number of occurrences when all input buffers of a port were full and outbound buffer-to-buffer credit transitioned to zero, i.e., there became no credit to provide to other side.")
_FcmPortClass2RxFrames_Type = Counter64
_FcmPortClass2RxFrames_Object = MibTableColumn
fcmPortClass2RxFrames = _FcmPortClass2RxFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 3),
    _FcmPortClass2RxFrames_Type()
)
fcmPortClass2RxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClass2RxFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClass2RxFrames.setDescription("The number of Class 2 frames received at this port.")
_FcmPortClass2RxOctets_Type = Counter64
_FcmPortClass2RxOctets_Object = MibTableColumn
fcmPortClass2RxOctets = _FcmPortClass2RxOctets_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 4),
    _FcmPortClass2RxOctets_Type()
)
fcmPortClass2RxOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClass2RxOctets.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClass2RxOctets.setDescription("The number of octets contained in Class 2 frames received at this port.")
_FcmPortClass2TxFrames_Type = Counter64
_FcmPortClass2TxFrames_Object = MibTableColumn
fcmPortClass2TxFrames = _FcmPortClass2TxFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 5),
    _FcmPortClass2TxFrames_Type()
)
fcmPortClass2TxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClass2TxFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClass2TxFrames.setDescription("The number of Class 2 frames transmitted out of this port.")
_FcmPortClass2TxOctets_Type = Counter64
_FcmPortClass2TxOctets_Object = MibTableColumn
fcmPortClass2TxOctets = _FcmPortClass2TxOctets_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 6),
    _FcmPortClass2TxOctets_Type()
)
fcmPortClass2TxOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClass2TxOctets.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClass2TxOctets.setDescription("The number of octets contained in Class 2 frames transmitted out of this port.")
_FcmPortClass2Discards_Type = Counter64
_FcmPortClass2Discards_Object = MibTableColumn
fcmPortClass2Discards = _FcmPortClass2Discards_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 7),
    _FcmPortClass2Discards_Type()
)
fcmPortClass2Discards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClass2Discards.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClass2Discards.setDescription("The number of Class 2 frames that were discarded upon reception at this port.")
_FcmPortClass2RxFbsyFrames_Type = Counter64
_FcmPortClass2RxFbsyFrames_Object = MibTableColumn
fcmPortClass2RxFbsyFrames = _FcmPortClass2RxFbsyFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 8),
    _FcmPortClass2RxFbsyFrames_Type()
)
fcmPortClass2RxFbsyFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClass2RxFbsyFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClass2RxFbsyFrames.setDescription("The number of times that F_BSY was returned to this port as a result of a Class 2 frame that could not be delivered to the other end of the link. This can occur when either the fabric or the destination port is temporarily busy. Note that this counter will never increment for an F_Port.")
_FcmPortClass2RxPbsyFrames_Type = Counter64
_FcmPortClass2RxPbsyFrames_Object = MibTableColumn
fcmPortClass2RxPbsyFrames = _FcmPortClass2RxPbsyFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 9),
    _FcmPortClass2RxPbsyFrames_Type()
)
fcmPortClass2RxPbsyFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClass2RxPbsyFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClass2RxPbsyFrames.setDescription("The number of times that P_BSY was returned to this port as a result of a Class 2 frame that could not be delivered to the other end of the link. This can occur when the destination port is temporarily busy.")
_FcmPortClass2RxFrjtFrames_Type = Counter64
_FcmPortClass2RxFrjtFrames_Object = MibTableColumn
fcmPortClass2RxFrjtFrames = _FcmPortClass2RxFrjtFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 10),
    _FcmPortClass2RxFrjtFrames_Type()
)
fcmPortClass2RxFrjtFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClass2RxFrjtFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClass2RxFrjtFrames.setDescription("The number of times that F_RJT was returned to this port as a result of a Class 2 frame that was rejected by the fabric. Note that this counter will never increment for an F_Port.")
_FcmPortClass2RxPrjtFrames_Type = Counter64
_FcmPortClass2RxPrjtFrames_Object = MibTableColumn
fcmPortClass2RxPrjtFrames = _FcmPortClass2RxPrjtFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 11),
    _FcmPortClass2RxPrjtFrames_Type()
)
fcmPortClass2RxPrjtFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClass2RxPrjtFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClass2RxPrjtFrames.setDescription("The number of times that P_RJT was returned to this port as a result of a Class 2 frame that was rejected at the destination N_Port.")
_FcmPortClass2TxFbsyFrames_Type = Counter64
_FcmPortClass2TxFbsyFrames_Object = MibTableColumn
fcmPortClass2TxFbsyFrames = _FcmPortClass2TxFbsyFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 12),
    _FcmPortClass2TxFbsyFrames_Type()
)
fcmPortClass2TxFbsyFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClass2TxFbsyFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClass2TxFbsyFrames.setDescription("The number of times that F_BSY was generated by this port as a result of a Class 2 frame that could not be delivered because either the Fabric or the destination port was temporarily busy. Note that this counter will never increment for an N_Port.")
_FcmPortClass2TxPbsyFrames_Type = Counter64
_FcmPortClass2TxPbsyFrames_Object = MibTableColumn
fcmPortClass2TxPbsyFrames = _FcmPortClass2TxPbsyFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 13),
    _FcmPortClass2TxPbsyFrames_Type()
)
fcmPortClass2TxPbsyFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClass2TxPbsyFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClass2TxPbsyFrames.setDescription("The number of times that P_BSY was generated by this port as a result of a Class 2 frame that could not be delivered because the destination port was temporarily busy. Note that this counter will never increment for an F_Port.")
_FcmPortClass2TxFrjtFrames_Type = Counter64
_FcmPortClass2TxFrjtFrames_Object = MibTableColumn
fcmPortClass2TxFrjtFrames = _FcmPortClass2TxFrjtFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 14),
    _FcmPortClass2TxFrjtFrames_Type()
)
fcmPortClass2TxFrjtFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClass2TxFrjtFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClass2TxFrjtFrames.setDescription("The number of times that F_RJT was generated by this port as a result of a Class 2 frame being rejected by the fabric. Note that this counter will never increment for an N_Port.")
_FcmPortClass2TxPrjtFrames_Type = Counter64
_FcmPortClass2TxPrjtFrames_Object = MibTableColumn
fcmPortClass2TxPrjtFrames = _FcmPortClass2TxPrjtFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 15),
    _FcmPortClass2TxPrjtFrames_Type()
)
fcmPortClass2TxPrjtFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClass2TxPrjtFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClass2TxPrjtFrames.setDescription("The number of times that P_RJT was generated by this port as a result of a Class 2 frame being rejected at the destination N_Port. Note that this counter will never increment for an F_Port.")
_FcmPortClass3RxFrames_Type = Counter64
_FcmPortClass3RxFrames_Object = MibTableColumn
fcmPortClass3RxFrames = _FcmPortClass3RxFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 16),
    _FcmPortClass3RxFrames_Type()
)
fcmPortClass3RxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClass3RxFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClass3RxFrames.setDescription("The number of Class 3 frames received at this port.")
_FcmPortClass3RxOctets_Type = Counter64
_FcmPortClass3RxOctets_Object = MibTableColumn
fcmPortClass3RxOctets = _FcmPortClass3RxOctets_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 17),
    _FcmPortClass3RxOctets_Type()
)
fcmPortClass3RxOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClass3RxOctets.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClass3RxOctets.setDescription("The number of octets contained in Class 3 frames received at this port.")
_FcmPortClass3TxFrames_Type = Counter64
_FcmPortClass3TxFrames_Object = MibTableColumn
fcmPortClass3TxFrames = _FcmPortClass3TxFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 18),
    _FcmPortClass3TxFrames_Type()
)
fcmPortClass3TxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClass3TxFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClass3TxFrames.setDescription("The number of Class 3 frames transmitted out of this port.")
_FcmPortClass3TxOctets_Type = Counter64
_FcmPortClass3TxOctets_Object = MibTableColumn
fcmPortClass3TxOctets = _FcmPortClass3TxOctets_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 19),
    _FcmPortClass3TxOctets_Type()
)
fcmPortClass3TxOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClass3TxOctets.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClass3TxOctets.setDescription("The number of octets contained in Class 3 frames transmitted out of this port.")
_FcmPortClass3Discards_Type = Counter64
_FcmPortClass3Discards_Object = MibTableColumn
fcmPortClass3Discards = _FcmPortClass3Discards_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 20),
    _FcmPortClass3Discards_Type()
)
fcmPortClass3Discards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClass3Discards.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClass3Discards.setDescription("The number of Class 3 frames that were discarded upon reception at this port.")
_FcmPortClassFRxFrames_Type = Counter32
_FcmPortClassFRxFrames_Object = MibTableColumn
fcmPortClassFRxFrames = _FcmPortClassFRxFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 21),
    _FcmPortClassFRxFrames_Type()
)
fcmPortClassFRxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClassFRxFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClassFRxFrames.setDescription("The number of Class F frames received at this port.")
_FcmPortClassFRxOctets_Type = Counter32
_FcmPortClassFRxOctets_Object = MibTableColumn
fcmPortClassFRxOctets = _FcmPortClassFRxOctets_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 22),
    _FcmPortClassFRxOctets_Type()
)
fcmPortClassFRxOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClassFRxOctets.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClassFRxOctets.setDescription("The number of octets contained in Class F frames received at this port.")
_FcmPortClassFTxFrames_Type = Counter32
_FcmPortClassFTxFrames_Object = MibTableColumn
fcmPortClassFTxFrames = _FcmPortClassFTxFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 23),
    _FcmPortClassFTxFrames_Type()
)
fcmPortClassFTxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClassFTxFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClassFTxFrames.setDescription("The number of Class F frames transmitted out of this port.")
_FcmPortClassFTxOctets_Type = Counter32
_FcmPortClassFTxOctets_Object = MibTableColumn
fcmPortClassFTxOctets = _FcmPortClassFTxOctets_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 24),
    _FcmPortClassFTxOctets_Type()
)
fcmPortClassFTxOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClassFTxOctets.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClassFTxOctets.setDescription("The number of octets contained in Class F frames transmitted out of this port.")
_FcmPortClassFDiscards_Type = Counter32
_FcmPortClassFDiscards_Object = MibTableColumn
fcmPortClassFDiscards = _FcmPortClassFDiscards_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 4, 1, 25),
    _FcmPortClassFDiscards_Type()
)
fcmPortClassFDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortClassFDiscards.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClassFDiscards.setDescription("The number of Class F frames that were discarded upon reception at this port.")
_FcmPortLcStatsTable_Object = MibTable
fcmPortLcStatsTable = _FcmPortLcStatsTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 5)
)
if mibBuilder.loadTexts:
    fcmPortLcStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcStatsTable.setDescription("A list of Counter32-based statistics for systems that do not support Counter64.")
_FcmPortLcStatsEntry_Object = MibTableRow
fcmPortLcStatsEntry = _FcmPortLcStatsEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 5, 1)
)
if mibBuilder.loadTexts:
    fcmPortLcStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcStatsEntry.setReference("The Interfaces Group MIB, RFC 2863, June 2000.")
if mibBuilder.loadTexts:
    fcmPortLcStatsEntry.setDescription("An entry containing low-capacity (i.e., based on Counter32) statistics for a Fibre Channel port. If any counter in this table suffers a discontinuity, the value of ifCounterDiscontinuityTime (defined in the IF-MIB) must be updated.")
_FcmPortLcBBCreditZeros_Type = Counter32
_FcmPortLcBBCreditZeros_Object = MibTableColumn
fcmPortLcBBCreditZeros = _FcmPortLcBBCreditZeros_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 5, 1, 1),
    _FcmPortLcBBCreditZeros_Type()
)
fcmPortLcBBCreditZeros.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLcBBCreditZeros.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcBBCreditZeros.setDescription("The number of transitions in/out of the buffer-to-buffer credit zero state. The other side is not providing any credit.")
_FcmPortLcFullInputBuffers_Type = Counter32
_FcmPortLcFullInputBuffers_Object = MibTableColumn
fcmPortLcFullInputBuffers = _FcmPortLcFullInputBuffers_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 5, 1, 2),
    _FcmPortLcFullInputBuffers_Type()
)
fcmPortLcFullInputBuffers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLcFullInputBuffers.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcFullInputBuffers.setDescription("The number of occurrences when all input buffers of a port were full and outbound buffer-to-buffer credit transitioned to zero, i.e., there became no credit to provide to other side.")
_FcmPortLcClass2RxFrames_Type = Counter32
_FcmPortLcClass2RxFrames_Object = MibTableColumn
fcmPortLcClass2RxFrames = _FcmPortLcClass2RxFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 5, 1, 3),
    _FcmPortLcClass2RxFrames_Type()
)
fcmPortLcClass2RxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLcClass2RxFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcClass2RxFrames.setDescription("The number of Class 2 frames received at this port.")
_FcmPortLcClass2RxOctets_Type = Counter32
_FcmPortLcClass2RxOctets_Object = MibTableColumn
fcmPortLcClass2RxOctets = _FcmPortLcClass2RxOctets_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 5, 1, 4),
    _FcmPortLcClass2RxOctets_Type()
)
fcmPortLcClass2RxOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLcClass2RxOctets.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcClass2RxOctets.setDescription("The number of octets contained in Class 2 frames received at this port.")
_FcmPortLcClass2TxFrames_Type = Counter32
_FcmPortLcClass2TxFrames_Object = MibTableColumn
fcmPortLcClass2TxFrames = _FcmPortLcClass2TxFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 5, 1, 5),
    _FcmPortLcClass2TxFrames_Type()
)
fcmPortLcClass2TxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLcClass2TxFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcClass2TxFrames.setDescription("The number of Class 2 frames transmitted out of this port.")
_FcmPortLcClass2TxOctets_Type = Counter32
_FcmPortLcClass2TxOctets_Object = MibTableColumn
fcmPortLcClass2TxOctets = _FcmPortLcClass2TxOctets_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 5, 1, 6),
    _FcmPortLcClass2TxOctets_Type()
)
fcmPortLcClass2TxOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLcClass2TxOctets.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcClass2TxOctets.setDescription("The number of octets contained in Class 2 frames transmitted out of this port.")
_FcmPortLcClass2Discards_Type = Counter32
_FcmPortLcClass2Discards_Object = MibTableColumn
fcmPortLcClass2Discards = _FcmPortLcClass2Discards_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 5, 1, 7),
    _FcmPortLcClass2Discards_Type()
)
fcmPortLcClass2Discards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLcClass2Discards.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcClass2Discards.setDescription("The number of Class 2 frames that were discarded upon reception at this port.")
_FcmPortLcClass2RxFbsyFrames_Type = Counter32
_FcmPortLcClass2RxFbsyFrames_Object = MibTableColumn
fcmPortLcClass2RxFbsyFrames = _FcmPortLcClass2RxFbsyFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 5, 1, 8),
    _FcmPortLcClass2RxFbsyFrames_Type()
)
fcmPortLcClass2RxFbsyFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLcClass2RxFbsyFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcClass2RxFbsyFrames.setDescription("The number of times that F_BSY was returned to this port as a result of a Class 2 frame that could not be delivered to the other end of the link. This can occur when either the fabric or the destination port is temporarily busy. Note that this counter will never increment for an F_Port.")
_FcmPortLcClass2RxPbsyFrames_Type = Counter32
_FcmPortLcClass2RxPbsyFrames_Object = MibTableColumn
fcmPortLcClass2RxPbsyFrames = _FcmPortLcClass2RxPbsyFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 5, 1, 9),
    _FcmPortLcClass2RxPbsyFrames_Type()
)
fcmPortLcClass2RxPbsyFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLcClass2RxPbsyFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcClass2RxPbsyFrames.setDescription("The number of times that P_BSY was returned to this port as a result of a Class 2 frame that could not be delivered to the other end of the link. This can occur when the destination port is temporarily busy.")
_FcmPortLcClass2RxFrjtFrames_Type = Counter32
_FcmPortLcClass2RxFrjtFrames_Object = MibTableColumn
fcmPortLcClass2RxFrjtFrames = _FcmPortLcClass2RxFrjtFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 5, 1, 10),
    _FcmPortLcClass2RxFrjtFrames_Type()
)
fcmPortLcClass2RxFrjtFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLcClass2RxFrjtFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcClass2RxFrjtFrames.setDescription("The number of times that F_RJT was returned to this port as a result of a Class 2 frame that was rejected by the fabric. Note that this counter will never increment for an F_Port.")
_FcmPortLcClass2RxPrjtFrames_Type = Counter32
_FcmPortLcClass2RxPrjtFrames_Object = MibTableColumn
fcmPortLcClass2RxPrjtFrames = _FcmPortLcClass2RxPrjtFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 5, 1, 11),
    _FcmPortLcClass2RxPrjtFrames_Type()
)
fcmPortLcClass2RxPrjtFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLcClass2RxPrjtFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcClass2RxPrjtFrames.setDescription("The number of times that P_RJT was returned to this port as a result of a Class 2 frame that was rejected at the destination N_Port.")
_FcmPortLcClass2TxFbsyFrames_Type = Counter32
_FcmPortLcClass2TxFbsyFrames_Object = MibTableColumn
fcmPortLcClass2TxFbsyFrames = _FcmPortLcClass2TxFbsyFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 5, 1, 12),
    _FcmPortLcClass2TxFbsyFrames_Type()
)
fcmPortLcClass2TxFbsyFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLcClass2TxFbsyFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcClass2TxFbsyFrames.setDescription("The number of times that F_BSY was generated by this port as a result of a Class 2 frame that could not be delivered because either the Fabric or the destination port was temporarily busy. Note that this counter will never increment for an N_Port.")
_FcmPortLcClass2TxPbsyFrames_Type = Counter32
_FcmPortLcClass2TxPbsyFrames_Object = MibTableColumn
fcmPortLcClass2TxPbsyFrames = _FcmPortLcClass2TxPbsyFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 5, 1, 13),
    _FcmPortLcClass2TxPbsyFrames_Type()
)
fcmPortLcClass2TxPbsyFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLcClass2TxPbsyFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcClass2TxPbsyFrames.setDescription("The number of times that P_BSY was generated by this port as a result of a Class 2 frame that could not be delivered because the destination port was temporarily busy. Note that this counter will never increment for an F_Port.")
_FcmPortLcClass2TxFrjtFrames_Type = Counter32
_FcmPortLcClass2TxFrjtFrames_Object = MibTableColumn
fcmPortLcClass2TxFrjtFrames = _FcmPortLcClass2TxFrjtFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 5, 1, 14),
    _FcmPortLcClass2TxFrjtFrames_Type()
)
fcmPortLcClass2TxFrjtFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLcClass2TxFrjtFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcClass2TxFrjtFrames.setDescription("The number of times that F_RJT was generated by this port as a result of a Class 2 frame being rejected by the fabric. Note that this counter will never increment for an N_Port.")
_FcmPortLcClass2TxPrjtFrames_Type = Counter32
_FcmPortLcClass2TxPrjtFrames_Object = MibTableColumn
fcmPortLcClass2TxPrjtFrames = _FcmPortLcClass2TxPrjtFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 5, 1, 15),
    _FcmPortLcClass2TxPrjtFrames_Type()
)
fcmPortLcClass2TxPrjtFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLcClass2TxPrjtFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcClass2TxPrjtFrames.setDescription("The number of times that P_RJT was generated by this port as a result of a Class 2 frame being rejected at the destination N_Port. Note that this counter will never increment for an F_Port.")
_FcmPortLcClass3RxFrames_Type = Counter32
_FcmPortLcClass3RxFrames_Object = MibTableColumn
fcmPortLcClass3RxFrames = _FcmPortLcClass3RxFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 5, 1, 16),
    _FcmPortLcClass3RxFrames_Type()
)
fcmPortLcClass3RxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLcClass3RxFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcClass3RxFrames.setDescription("The number of Class 3 frames received at this port.")
_FcmPortLcClass3RxOctets_Type = Counter32
_FcmPortLcClass3RxOctets_Object = MibTableColumn
fcmPortLcClass3RxOctets = _FcmPortLcClass3RxOctets_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 5, 1, 17),
    _FcmPortLcClass3RxOctets_Type()
)
fcmPortLcClass3RxOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLcClass3RxOctets.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcClass3RxOctets.setDescription("The number of octets contained in Class 3 frames received at this port.")
_FcmPortLcClass3TxFrames_Type = Counter32
_FcmPortLcClass3TxFrames_Object = MibTableColumn
fcmPortLcClass3TxFrames = _FcmPortLcClass3TxFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 5, 1, 18),
    _FcmPortLcClass3TxFrames_Type()
)
fcmPortLcClass3TxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLcClass3TxFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcClass3TxFrames.setDescription("The number of Class 3 frames transmitted out of this port.")
_FcmPortLcClass3TxOctets_Type = Counter32
_FcmPortLcClass3TxOctets_Object = MibTableColumn
fcmPortLcClass3TxOctets = _FcmPortLcClass3TxOctets_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 5, 1, 19),
    _FcmPortLcClass3TxOctets_Type()
)
fcmPortLcClass3TxOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLcClass3TxOctets.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcClass3TxOctets.setDescription("The number of octets contained in Class 3 frames transmitted out of this port.")
_FcmPortLcClass3Discards_Type = Counter32
_FcmPortLcClass3Discards_Object = MibTableColumn
fcmPortLcClass3Discards = _FcmPortLcClass3Discards_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 5, 1, 20),
    _FcmPortLcClass3Discards_Type()
)
fcmPortLcClass3Discards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLcClass3Discards.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcClass3Discards.setDescription("The number of Class 3 frames that were discarded upon reception at this port.")
_FcmPortErrorsTable_Object = MibTable
fcmPortErrorsTable = _FcmPortErrorsTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 6)
)
if mibBuilder.loadTexts:
    fcmPortErrorsTable.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortErrorsTable.setDescription("Error counters for Fibre Channel ports.")
_FcmPortErrorsEntry_Object = MibTableRow
fcmPortErrorsEntry = _FcmPortErrorsEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 6, 1)
)
if mibBuilder.loadTexts:
    fcmPortErrorsEntry.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortErrorsEntry.setReference("The Interfaces Group MIB, RFC 2863, June 2000.")
if mibBuilder.loadTexts:
    fcmPortErrorsEntry.setDescription("Error counters for a Fibre Channel port. If any counter in this table suffers a discontinuity, the value of ifCounterDiscontinuityTime (defined in the IF-MIB) must be updated.")
_FcmPortRxLinkResets_Type = Counter32
_FcmPortRxLinkResets_Object = MibTableColumn
fcmPortRxLinkResets = _FcmPortRxLinkResets_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 6, 1, 1),
    _FcmPortRxLinkResets_Type()
)
fcmPortRxLinkResets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortRxLinkResets.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortRxLinkResets.setDescription("The number of Link Reset (LR) Primitive Sequences received.")
_FcmPortTxLinkResets_Type = Counter32
_FcmPortTxLinkResets_Object = MibTableColumn
fcmPortTxLinkResets = _FcmPortTxLinkResets_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 6, 1, 2),
    _FcmPortTxLinkResets_Type()
)
fcmPortTxLinkResets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortTxLinkResets.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortTxLinkResets.setDescription("The number of Link Reset (LR) Primitive Sequences transmitted.")
_FcmPortLinkResets_Type = Counter32
_FcmPortLinkResets_Object = MibTableColumn
fcmPortLinkResets = _FcmPortLinkResets_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 6, 1, 3),
    _FcmPortLinkResets_Type()
)
fcmPortLinkResets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLinkResets.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLinkResets.setDescription("The number of times the reset link protocol was initiated on this port. This includes the number of Loop Initialization Primitive (LIP) events on an arbitrated loop port.")
_FcmPortRxOfflineSequences_Type = Counter32
_FcmPortRxOfflineSequences_Object = MibTableColumn
fcmPortRxOfflineSequences = _FcmPortRxOfflineSequences_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 6, 1, 4),
    _FcmPortRxOfflineSequences_Type()
)
fcmPortRxOfflineSequences.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortRxOfflineSequences.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortRxOfflineSequences.setDescription("The number of Offline (OLS) Primitive Sequences received at this port.")
_FcmPortTxOfflineSequences_Type = Counter32
_FcmPortTxOfflineSequences_Object = MibTableColumn
fcmPortTxOfflineSequences = _FcmPortTxOfflineSequences_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 6, 1, 5),
    _FcmPortTxOfflineSequences_Type()
)
fcmPortTxOfflineSequences.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortTxOfflineSequences.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortTxOfflineSequences.setDescription("The number of Offline (OLS) Primitive Sequences transmitted by this port.")
_FcmPortLinkFailures_Type = Counter32
_FcmPortLinkFailures_Object = MibTableColumn
fcmPortLinkFailures = _FcmPortLinkFailures_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 6, 1, 6),
    _FcmPortLinkFailures_Type()
)
fcmPortLinkFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLinkFailures.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLinkFailures.setReference("FC-PH, rev 4.3, 1 June 1994, section 29.8 [FC-PH].")
if mibBuilder.loadTexts:
    fcmPortLinkFailures.setDescription("The number of link failures. This count is part of FC-PH's Link Error Status Block (LESB).")
_FcmPortLossofSynchs_Type = Counter32
_FcmPortLossofSynchs_Object = MibTableColumn
fcmPortLossofSynchs = _FcmPortLossofSynchs_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 6, 1, 7),
    _FcmPortLossofSynchs_Type()
)
fcmPortLossofSynchs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLossofSynchs.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLossofSynchs.setReference("FC-PH, rev 4.3, 1 June 1994, section 29.8.")
if mibBuilder.loadTexts:
    fcmPortLossofSynchs.setDescription("The number of instances of synchronization loss detected at this port. This count is part of FC-PH's Link Error Status Block (LESB).")
_FcmPortLossofSignals_Type = Counter32
_FcmPortLossofSignals_Object = MibTableColumn
fcmPortLossofSignals = _FcmPortLossofSignals_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 6, 1, 8),
    _FcmPortLossofSignals_Type()
)
fcmPortLossofSignals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortLossofSignals.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLossofSignals.setReference("FC-PH, rev 4.3, 1 June 1994, section 29.8.")
if mibBuilder.loadTexts:
    fcmPortLossofSignals.setDescription("The number of instances of signal loss detected at this port. This count is part of FC-PH's Link Error Status Block (LESB).")
_FcmPortPrimSeqProtocolErrors_Type = Counter32
_FcmPortPrimSeqProtocolErrors_Object = MibTableColumn
fcmPortPrimSeqProtocolErrors = _FcmPortPrimSeqProtocolErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 6, 1, 9),
    _FcmPortPrimSeqProtocolErrors_Type()
)
fcmPortPrimSeqProtocolErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortPrimSeqProtocolErrors.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortPrimSeqProtocolErrors.setReference("FC-PH, rev 4.3, 1 June 1994, section 29.8.")
if mibBuilder.loadTexts:
    fcmPortPrimSeqProtocolErrors.setDescription("The number of primitive sequence protocol errors detected at this port. This count is part of FC-PH's Link Error Status Block (LESB).")
_FcmPortInvalidTxWords_Type = Counter32
_FcmPortInvalidTxWords_Object = MibTableColumn
fcmPortInvalidTxWords = _FcmPortInvalidTxWords_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 6, 1, 10),
    _FcmPortInvalidTxWords_Type()
)
fcmPortInvalidTxWords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortInvalidTxWords.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortInvalidTxWords.setReference("FC-PH, rev 4.3, 1 June 1994, section 29.8.")
if mibBuilder.loadTexts:
    fcmPortInvalidTxWords.setDescription("The number of invalid transmission words received at this port. This count is part of FC-PH's Link Error Status Block (LESB).")
_FcmPortInvalidCRCs_Type = Counter32
_FcmPortInvalidCRCs_Object = MibTableColumn
fcmPortInvalidCRCs = _FcmPortInvalidCRCs_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 6, 1, 11),
    _FcmPortInvalidCRCs_Type()
)
fcmPortInvalidCRCs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortInvalidCRCs.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortInvalidCRCs.setReference("FC-PH, rev 4.3, 1 June 1994, section 29.8.")
if mibBuilder.loadTexts:
    fcmPortInvalidCRCs.setDescription("The number of frames received with an invalid CRC. This count is part of FC-PH's Link Error Status Block (LESB).")
_FcmPortInvalidOrderedSets_Type = Counter32
_FcmPortInvalidOrderedSets_Object = MibTableColumn
fcmPortInvalidOrderedSets = _FcmPortInvalidOrderedSets_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 6, 1, 12),
    _FcmPortInvalidOrderedSets_Type()
)
fcmPortInvalidOrderedSets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortInvalidOrderedSets.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortInvalidOrderedSets.setDescription("The number of invalid ordered sets received at this port.")
_FcmPortFrameTooLongs_Type = Counter32
_FcmPortFrameTooLongs_Object = MibTableColumn
fcmPortFrameTooLongs = _FcmPortFrameTooLongs_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 6, 1, 13),
    _FcmPortFrameTooLongs_Type()
)
fcmPortFrameTooLongs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortFrameTooLongs.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortFrameTooLongs.setDescription("The number of frames received at this port for which the frame length was greater than what was agreed to in FLOGI/PLOGI. This could be caused by losing the end of frame delimiter.")
_FcmPortTruncatedFrames_Type = Counter32
_FcmPortTruncatedFrames_Object = MibTableColumn
fcmPortTruncatedFrames = _FcmPortTruncatedFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 6, 1, 14),
    _FcmPortTruncatedFrames_Type()
)
fcmPortTruncatedFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortTruncatedFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortTruncatedFrames.setDescription("The number of frames received at this port for which the frame length was less than the minimum indicated by the frame header - normally 24 bytes, but it could be more if the DFCTL field indicates an optional header should have been present.")
_FcmPortAddressErrors_Type = Counter32
_FcmPortAddressErrors_Object = MibTableColumn
fcmPortAddressErrors = _FcmPortAddressErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 6, 1, 15),
    _FcmPortAddressErrors_Type()
)
fcmPortAddressErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortAddressErrors.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortAddressErrors.setDescription("The number of frames received with unknown addressing; for example, an unknown SID or DID.")
_FcmPortDelimiterErrors_Type = Counter32
_FcmPortDelimiterErrors_Object = MibTableColumn
fcmPortDelimiterErrors = _FcmPortDelimiterErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 6, 1, 16),
    _FcmPortDelimiterErrors_Type()
)
fcmPortDelimiterErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortDelimiterErrors.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortDelimiterErrors.setDescription("The number of invalid frame delimiters received at this port. An example is a frame with a class 2 start and a class 3 at the end.")
_FcmPortEncodingDisparityErrors_Type = Counter32
_FcmPortEncodingDisparityErrors_Object = MibTableColumn
fcmPortEncodingDisparityErrors = _FcmPortEncodingDisparityErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 6, 1, 17),
    _FcmPortEncodingDisparityErrors_Type()
)
fcmPortEncodingDisparityErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortEncodingDisparityErrors.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortEncodingDisparityErrors.setDescription("The number of encoding disparity errors received at this port.")
_FcmPortOtherErrors_Type = Counter32
_FcmPortOtherErrors_Object = MibTableColumn
fcmPortOtherErrors = _FcmPortOtherErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 6, 1, 18),
    _FcmPortOtherErrors_Type()
)
fcmPortOtherErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmPortOtherErrors.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortOtherErrors.setDescription("The number of errors that were detected on this port but not counted by any other error counter in this row.")
_FcmFxPortTable_Object = MibTable
fcmFxPortTable = _FcmFxPortTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 7)
)
if mibBuilder.loadTexts:
    fcmFxPortTable.setStatus("current")
if mibBuilder.loadTexts:
    fcmFxPortTable.setDescription("Additional information about Fibre Channel ports that is specific to Fx_Ports. This table will contain one entry for each fcmPortTable entry that represents an Fx_Port.")
_FcmFxPortEntry_Object = MibTableRow
fcmFxPortEntry = _FcmFxPortEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 7, 1)
)
fcmFxPortEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    fcmFxPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    fcmFxPortEntry.setDescription("Each entry contains information about a specific Fx_Port.")
_FcmFxPortRatov_Type = Unsigned32
_FcmFxPortRatov_Object = MibTableColumn
fcmFxPortRatov = _FcmFxPortRatov_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 7, 1, 1),
    _FcmFxPortRatov_Type()
)
fcmFxPortRatov.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmFxPortRatov.setStatus("current")
if mibBuilder.loadTexts:
    fcmFxPortRatov.setUnits("milliseconds")
if mibBuilder.loadTexts:
    fcmFxPortRatov.setDescription("The Resource_Allocation_Timeout Value configured for this Fx_Port. This is used as the timeout value for determining when to reuse an Nx_Port resource such as a Recovery_Qualifier. It represents the Error_Detect_Timeout value (see fcmFxPortEdtov) plus twice the maximum time that a frame may be delayed within the Fabric and still be delivered.")
_FcmFxPortEdtov_Type = Unsigned32
_FcmFxPortEdtov_Object = MibTableColumn
fcmFxPortEdtov = _FcmFxPortEdtov_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 7, 1, 2),
    _FcmFxPortEdtov_Type()
)
fcmFxPortEdtov.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmFxPortEdtov.setStatus("current")
if mibBuilder.loadTexts:
    fcmFxPortEdtov.setUnits("milliseconds")
if mibBuilder.loadTexts:
    fcmFxPortEdtov.setDescription("The Error_Detect_Timeout value configured for this Fx_Port. This is used as the timeout value for detecting an error condition.")
_FcmFxPortRttov_Type = Unsigned32
_FcmFxPortRttov_Object = MibTableColumn
fcmFxPortRttov = _FcmFxPortRttov_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 7, 1, 3),
    _FcmFxPortRttov_Type()
)
fcmFxPortRttov.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmFxPortRttov.setStatus("current")
if mibBuilder.loadTexts:
    fcmFxPortRttov.setUnits("milliseconds")
if mibBuilder.loadTexts:
    fcmFxPortRttov.setDescription("The Receiver_Transmitter_Timeout value of this Fx_Port. This is used by the receiver logic to detect a Loss of Synchronization.")
_FcmFxPortHoldTime_Type = Unsigned32
_FcmFxPortHoldTime_Object = MibTableColumn
fcmFxPortHoldTime = _FcmFxPortHoldTime_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 7, 1, 4),
    _FcmFxPortHoldTime_Type()
)
fcmFxPortHoldTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmFxPortHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    fcmFxPortHoldTime.setUnits("microseconds")
if mibBuilder.loadTexts:
    fcmFxPortHoldTime.setDescription("The maximum time that this Fx_Port shall hold a frame before discarding the frame if it is unable to deliver the frame. The value 0 means that this Fx_Port does not support this parameter.")
_FcmFxPortCapBbCreditMax_Type = FcBbCredit
_FcmFxPortCapBbCreditMax_Object = MibTableColumn
fcmFxPortCapBbCreditMax = _FcmFxPortCapBbCreditMax_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 7, 1, 5),
    _FcmFxPortCapBbCreditMax_Type()
)
fcmFxPortCapBbCreditMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmFxPortCapBbCreditMax.setStatus("current")
if mibBuilder.loadTexts:
    fcmFxPortCapBbCreditMax.setUnits("buffers")
if mibBuilder.loadTexts:
    fcmFxPortCapBbCreditMax.setDescription("The maximum number of receive buffers that this port is capable of making available for holding frames from attached Nx_Port(s).")
_FcmFxPortCapBbCreditMin_Type = FcBbCredit
_FcmFxPortCapBbCreditMin_Object = MibTableColumn
fcmFxPortCapBbCreditMin = _FcmFxPortCapBbCreditMin_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 7, 1, 6),
    _FcmFxPortCapBbCreditMin_Type()
)
fcmFxPortCapBbCreditMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmFxPortCapBbCreditMin.setStatus("current")
if mibBuilder.loadTexts:
    fcmFxPortCapBbCreditMin.setUnits("buffers")
if mibBuilder.loadTexts:
    fcmFxPortCapBbCreditMin.setDescription("The minimum number of receive buffers that this port is capable of making available for holding frames from attached Nx_Port(s).")
_FcmFxPortCapDataFieldSizeMax_Type = FcDataFieldSize
_FcmFxPortCapDataFieldSizeMax_Object = MibTableColumn
fcmFxPortCapDataFieldSizeMax = _FcmFxPortCapDataFieldSizeMax_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 7, 1, 7),
    _FcmFxPortCapDataFieldSizeMax_Type()
)
fcmFxPortCapDataFieldSizeMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmFxPortCapDataFieldSizeMax.setStatus("current")
if mibBuilder.loadTexts:
    fcmFxPortCapDataFieldSizeMax.setUnits("bytes")
if mibBuilder.loadTexts:
    fcmFxPortCapDataFieldSizeMax.setDescription("The maximum size in bytes of the Data Field in a frame that this Fx_Port is capable of receiving from an attached Nx_Port.")
_FcmFxPortCapDataFieldSizeMin_Type = FcDataFieldSize
_FcmFxPortCapDataFieldSizeMin_Object = MibTableColumn
fcmFxPortCapDataFieldSizeMin = _FcmFxPortCapDataFieldSizeMin_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 7, 1, 8),
    _FcmFxPortCapDataFieldSizeMin_Type()
)
fcmFxPortCapDataFieldSizeMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmFxPortCapDataFieldSizeMin.setStatus("current")
if mibBuilder.loadTexts:
    fcmFxPortCapDataFieldSizeMin.setUnits("bytes")
if mibBuilder.loadTexts:
    fcmFxPortCapDataFieldSizeMin.setDescription("The minimum size in bytes of the Data Field in a frame that this Fx_Port is capable of receiving from an attached Nx_Port.")
_FcmFxPortCapClass2SeqDeliv_Type = TruthValue
_FcmFxPortCapClass2SeqDeliv_Object = MibTableColumn
fcmFxPortCapClass2SeqDeliv = _FcmFxPortCapClass2SeqDeliv_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 7, 1, 9),
    _FcmFxPortCapClass2SeqDeliv_Type()
)
fcmFxPortCapClass2SeqDeliv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmFxPortCapClass2SeqDeliv.setStatus("current")
if mibBuilder.loadTexts:
    fcmFxPortCapClass2SeqDeliv.setDescription("An indication of whether this Fx_Port is capable of supporting Class 2 Sequential Delivery.")
_FcmFxPortCapClass3SeqDeliv_Type = TruthValue
_FcmFxPortCapClass3SeqDeliv_Object = MibTableColumn
fcmFxPortCapClass3SeqDeliv = _FcmFxPortCapClass3SeqDeliv_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 7, 1, 10),
    _FcmFxPortCapClass3SeqDeliv_Type()
)
fcmFxPortCapClass3SeqDeliv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmFxPortCapClass3SeqDeliv.setStatus("current")
if mibBuilder.loadTexts:
    fcmFxPortCapClass3SeqDeliv.setDescription("An indication of whether this Fx_Port is capable of supporting Class 3 Sequential Delivery.")
_FcmFxPortCapHoldTimeMax_Type = Unsigned32
_FcmFxPortCapHoldTimeMax_Object = MibTableColumn
fcmFxPortCapHoldTimeMax = _FcmFxPortCapHoldTimeMax_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 7, 1, 11),
    _FcmFxPortCapHoldTimeMax_Type()
)
fcmFxPortCapHoldTimeMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmFxPortCapHoldTimeMax.setStatus("current")
if mibBuilder.loadTexts:
    fcmFxPortCapHoldTimeMax.setUnits("microseconds")
if mibBuilder.loadTexts:
    fcmFxPortCapHoldTimeMax.setDescription("The maximum holding time that this Fx_Port is capable of supporting.")
_FcmFxPortCapHoldTimeMin_Type = Unsigned32
_FcmFxPortCapHoldTimeMin_Object = MibTableColumn
fcmFxPortCapHoldTimeMin = _FcmFxPortCapHoldTimeMin_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 7, 1, 12),
    _FcmFxPortCapHoldTimeMin_Type()
)
fcmFxPortCapHoldTimeMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmFxPortCapHoldTimeMin.setStatus("current")
if mibBuilder.loadTexts:
    fcmFxPortCapHoldTimeMin.setUnits("microseconds")
if mibBuilder.loadTexts:
    fcmFxPortCapHoldTimeMin.setDescription("The minimum holding time that this Fx_Port is capable of supporting.")
_FcmISPortTable_Object = MibTable
fcmISPortTable = _FcmISPortTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 8)
)
if mibBuilder.loadTexts:
    fcmISPortTable.setStatus("current")
if mibBuilder.loadTexts:
    fcmISPortTable.setDescription("Additional information about E_Ports, B_Ports, and any other type of Fibre Channel port to which inter-switch links can be connected. This table will contain one entry for each fcmPortTable entry that represents such a port.")
_FcmISPortEntry_Object = MibTableRow
fcmISPortEntry = _FcmISPortEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 8, 1)
)
fcmISPortEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    fcmISPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    fcmISPortEntry.setDescription("Each entry contains information about a specific port connected to an inter-switch link.")
_FcmISPortClassFCredit_Type = FcBbCredit
_FcmISPortClassFCredit_Object = MibTableColumn
fcmISPortClassFCredit = _FcmISPortClassFCredit_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 8, 1, 1),
    _FcmISPortClassFCredit_Type()
)
fcmISPortClassFCredit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    fcmISPortClassFCredit.setStatus("current")
if mibBuilder.loadTexts:
    fcmISPortClassFCredit.setDescription("The maximum number of Class F data frames that can be transmitted by the inter-switch port without receipt of ACK or Link_Response frames.")
_FcmISPortClassFDataFieldSize_Type = FcDataFieldSize
_FcmISPortClassFDataFieldSize_Object = MibTableColumn
fcmISPortClassFDataFieldSize = _FcmISPortClassFDataFieldSize_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 8, 1, 2),
    _FcmISPortClassFDataFieldSize_Type()
)
fcmISPortClassFDataFieldSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmISPortClassFDataFieldSize.setStatus("current")
if mibBuilder.loadTexts:
    fcmISPortClassFDataFieldSize.setUnits("bytes")
if mibBuilder.loadTexts:
    fcmISPortClassFDataFieldSize.setDescription("The Receive Data Field Size that the inter-switch port has agreed to support for Class F frames to/from this port. The size specifies the largest Data Field Size for an FT_1 frame.")
_FcmFLoginTable_Object = MibTable
fcmFLoginTable = _FcmFLoginTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 9)
)
if mibBuilder.loadTexts:
    fcmFLoginTable.setStatus("current")
if mibBuilder.loadTexts:
    fcmFLoginTable.setDescription("A table that contains one entry for each Nx_Port logged- in/attached to a particular Fx_Port in the switch. Each entry contains the services parameters established during the most recent Fabric Login, explicit or implicit. Note that an Fx_Port may have one or more Nx_Ports attached to it.")
_FcmFLoginEntry_Object = MibTableRow
fcmFLoginEntry = _FcmFLoginEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 9, 1)
)
fcmFLoginEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "FC-MGMT-MIB", "fcmFLoginNxPortIndex"),
)
if mibBuilder.loadTexts:
    fcmFLoginEntry.setStatus("current")
if mibBuilder.loadTexts:
    fcmFLoginEntry.setDescription("An entry containing service parameters established from a successful Fabric Login.")


class _FcmFLoginNxPortIndex_Type(Unsigned32):
    """Custom type fcmFLoginNxPortIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_FcmFLoginNxPortIndex_Type.__name__ = "Unsigned32"
_FcmFLoginNxPortIndex_Object = MibTableColumn
fcmFLoginNxPortIndex = _FcmFLoginNxPortIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 9, 1, 1),
    _FcmFLoginNxPortIndex_Type()
)
fcmFLoginNxPortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    fcmFLoginNxPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    fcmFLoginNxPortIndex.setReference("The Interfaces Group MIB, RFC 2863, June 2000.")
if mibBuilder.loadTexts:
    fcmFLoginNxPortIndex.setDescription("An arbitrary integer that uniquely identifies an Nx_Port amongst all those attached to the Fx_Port indicated by ifIndex. After a value of this object is assigned to a particular Nx_Port, that value can be re-used when and only when it is assigned to the same Nx_Port, or, after a reset of the value of the relevant instance of ifCounterDiscontinuityTime.")
_FcmFLoginPortWwn_Type = FcNameIdOrZero
_FcmFLoginPortWwn_Object = MibTableColumn
fcmFLoginPortWwn = _FcmFLoginPortWwn_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 9, 1, 2),
    _FcmFLoginPortWwn_Type()
)
fcmFLoginPortWwn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmFLoginPortWwn.setStatus("current")
if mibBuilder.loadTexts:
    fcmFLoginPortWwn.setDescription("The port name of the attached Nx_Port, or the zero-length string if unknown.")
_FcmFLoginNodeWwn_Type = FcNameIdOrZero
_FcmFLoginNodeWwn_Object = MibTableColumn
fcmFLoginNodeWwn = _FcmFLoginNodeWwn_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 9, 1, 3),
    _FcmFLoginNodeWwn_Type()
)
fcmFLoginNodeWwn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmFLoginNodeWwn.setStatus("current")
if mibBuilder.loadTexts:
    fcmFLoginNodeWwn.setDescription("The node name of the attached Nx_Port, or the zero-length string if unknown.")
_FcmFLoginBbCreditModel_Type = FcBbCreditModel
_FcmFLoginBbCreditModel_Object = MibTableColumn
fcmFLoginBbCreditModel = _FcmFLoginBbCreditModel_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 9, 1, 4),
    _FcmFLoginBbCreditModel_Type()
)
fcmFLoginBbCreditModel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmFLoginBbCreditModel.setStatus("current")
if mibBuilder.loadTexts:
    fcmFLoginBbCreditModel.setDescription("The buffer-to-buffer credit model in use by the Fx_Port.")
_FcmFLoginBbCredit_Type = FcBbCredit
_FcmFLoginBbCredit_Object = MibTableColumn
fcmFLoginBbCredit = _FcmFLoginBbCredit_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 9, 1, 5),
    _FcmFLoginBbCredit_Type()
)
fcmFLoginBbCredit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmFLoginBbCredit.setStatus("current")
if mibBuilder.loadTexts:
    fcmFLoginBbCredit.setDescription("The number of buffers available for holding frames to be transmitted to the attached Nx_Port. These buffers are for buffer-to-buffer flow control in the direction from Fx_Port to Nx_Port.")
_FcmFLoginClassesAgreed_Type = FcClasses
_FcmFLoginClassesAgreed_Object = MibTableColumn
fcmFLoginClassesAgreed = _FcmFLoginClassesAgreed_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 9, 1, 6),
    _FcmFLoginClassesAgreed_Type()
)
fcmFLoginClassesAgreed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmFLoginClassesAgreed.setStatus("current")
if mibBuilder.loadTexts:
    fcmFLoginClassesAgreed.setDescription("The Classes of Service that the Fx_Port has agreed to support for this Nx_Port.")
_FcmFLoginClass2SeqDelivAgreed_Type = TruthValue
_FcmFLoginClass2SeqDelivAgreed_Object = MibTableColumn
fcmFLoginClass2SeqDelivAgreed = _FcmFLoginClass2SeqDelivAgreed_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 9, 1, 7),
    _FcmFLoginClass2SeqDelivAgreed_Type()
)
fcmFLoginClass2SeqDelivAgreed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmFLoginClass2SeqDelivAgreed.setStatus("current")
if mibBuilder.loadTexts:
    fcmFLoginClass2SeqDelivAgreed.setDescription("An indication of whether the Fx_Port has agreed to support Class 2 sequential delivery for this Nx_Port. This is only meaningful if Class 2 service has been agreed upon.")
_FcmFLoginClass2DataFieldSize_Type = FcDataFieldSize
_FcmFLoginClass2DataFieldSize_Object = MibTableColumn
fcmFLoginClass2DataFieldSize = _FcmFLoginClass2DataFieldSize_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 9, 1, 8),
    _FcmFLoginClass2DataFieldSize_Type()
)
fcmFLoginClass2DataFieldSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmFLoginClass2DataFieldSize.setStatus("current")
if mibBuilder.loadTexts:
    fcmFLoginClass2DataFieldSize.setDescription("The Receive Data Field Size that the Fx_Port has agreed to support for Class 2 frames to/from this Nx_Port. The size specifies the largest Data Field Size for an FT_1 frame. This is only meaningful if Class 2 service has been agreed upon.")
_FcmFLoginClass3SeqDelivAgreed_Type = TruthValue
_FcmFLoginClass3SeqDelivAgreed_Object = MibTableColumn
fcmFLoginClass3SeqDelivAgreed = _FcmFLoginClass3SeqDelivAgreed_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 9, 1, 9),
    _FcmFLoginClass3SeqDelivAgreed_Type()
)
fcmFLoginClass3SeqDelivAgreed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmFLoginClass3SeqDelivAgreed.setStatus("current")
if mibBuilder.loadTexts:
    fcmFLoginClass3SeqDelivAgreed.setDescription("An indication of whether the Fx_Port has agreed to support Class 3 sequential delivery for this Nx_Port. This is only meaningful if Class 3 service has been agreed upon.")
_FcmFLoginClass3DataFieldSize_Type = FcDataFieldSize
_FcmFLoginClass3DataFieldSize_Object = MibTableColumn
fcmFLoginClass3DataFieldSize = _FcmFLoginClass3DataFieldSize_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 9, 1, 10),
    _FcmFLoginClass3DataFieldSize_Type()
)
fcmFLoginClass3DataFieldSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmFLoginClass3DataFieldSize.setStatus("current")
if mibBuilder.loadTexts:
    fcmFLoginClass3DataFieldSize.setDescription("The Receive Data Field Size that the Fx_Port has agreed to support for Class 3 frames to/from this Nx_Port. The size specifies the largest Data Field Size for an FT_1 frame. This is only meaningful if Class 3 service has been agreed upon.")
_FcmLinkTable_Object = MibTable
fcmLinkTable = _FcmLinkTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 10)
)
if mibBuilder.loadTexts:
    fcmLinkTable.setStatus("current")
if mibBuilder.loadTexts:
    fcmLinkTable.setDescription("A table containing any Fibre Channel link information that is known to local Fibre Channel managed instances. One end of such a link is typically at a local port, but the table can also contain information on links for which neither end is a local port. If one end of a link terminates locally, then that end is termed 'end1'; the other end is termed 'end2'.")
_FcmLinkEntry_Object = MibTableRow
fcmLinkEntry = _FcmLinkEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 10, 1)
)
fcmLinkEntry.setIndexNames(
    (0, "FC-MGMT-MIB", "fcmInstanceIndex"),
    (0, "FC-MGMT-MIB", "fcmLinkIndex"),
)
if mibBuilder.loadTexts:
    fcmLinkEntry.setStatus("current")
if mibBuilder.loadTexts:
    fcmLinkEntry.setDescription("An entry containing information that a particular Fibre Channel managed instance has about a Fibre Channel link. The two ends of the link are called 'end1' and 'end2'.")


class _FcmLinkIndex_Type(Unsigned32):
    """Custom type fcmLinkIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_FcmLinkIndex_Type.__name__ = "Unsigned32"
_FcmLinkIndex_Object = MibTableColumn
fcmLinkIndex = _FcmLinkIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 10, 1, 1),
    _FcmLinkIndex_Type()
)
fcmLinkIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    fcmLinkIndex.setStatus("current")
if mibBuilder.loadTexts:
    fcmLinkIndex.setDescription("An arbitrary integer that uniquely identifies one link within the set of links about which a particular managed instance has information.")
_FcmLinkEnd1NodeWwn_Type = FcNameIdOrZero
_FcmLinkEnd1NodeWwn_Object = MibTableColumn
fcmLinkEnd1NodeWwn = _FcmLinkEnd1NodeWwn_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 10, 1, 2),
    _FcmLinkEnd1NodeWwn_Type()
)
fcmLinkEnd1NodeWwn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmLinkEnd1NodeWwn.setStatus("current")
if mibBuilder.loadTexts:
    fcmLinkEnd1NodeWwn.setDescription("The node name of end1, or the zero-length string if unknown.")
_FcmLinkEnd1PhysPortNumber_Type = Unsigned32
_FcmLinkEnd1PhysPortNumber_Object = MibTableColumn
fcmLinkEnd1PhysPortNumber = _FcmLinkEnd1PhysPortNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 10, 1, 3),
    _FcmLinkEnd1PhysPortNumber_Type()
)
fcmLinkEnd1PhysPortNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmLinkEnd1PhysPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    fcmLinkEnd1PhysPortNumber.setReference("FC-GS-3, section 6.1.2.2.5")
if mibBuilder.loadTexts:
    fcmLinkEnd1PhysPortNumber.setDescription("The physical port number of end1, or zero if unknown.")
_FcmLinkEnd1PortWwn_Type = FcNameIdOrZero
_FcmLinkEnd1PortWwn_Object = MibTableColumn
fcmLinkEnd1PortWwn = _FcmLinkEnd1PortWwn_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 10, 1, 4),
    _FcmLinkEnd1PortWwn_Type()
)
fcmLinkEnd1PortWwn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmLinkEnd1PortWwn.setStatus("current")
if mibBuilder.loadTexts:
    fcmLinkEnd1PortWwn.setDescription("The port WWN of end1, or the zero-length string if unknown. ('end1' is local if this value is equal to the value of fcmPortWwn in one of the rows of the fcmPortTable.)")
_FcmLinkEnd2NodeWwn_Type = FcNameIdOrZero
_FcmLinkEnd2NodeWwn_Object = MibTableColumn
fcmLinkEnd2NodeWwn = _FcmLinkEnd2NodeWwn_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 10, 1, 5),
    _FcmLinkEnd2NodeWwn_Type()
)
fcmLinkEnd2NodeWwn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmLinkEnd2NodeWwn.setStatus("current")
if mibBuilder.loadTexts:
    fcmLinkEnd2NodeWwn.setDescription("The node name of end2, or the zero-length string if unknown.")
_FcmLinkEnd2PhysPortNumber_Type = Unsigned32
_FcmLinkEnd2PhysPortNumber_Object = MibTableColumn
fcmLinkEnd2PhysPortNumber = _FcmLinkEnd2PhysPortNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 10, 1, 6),
    _FcmLinkEnd2PhysPortNumber_Type()
)
fcmLinkEnd2PhysPortNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmLinkEnd2PhysPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    fcmLinkEnd2PhysPortNumber.setReference("FC-GS-3, section 6.1.2.2.5")
if mibBuilder.loadTexts:
    fcmLinkEnd2PhysPortNumber.setDescription("The physical port number of end2, or zero if unknown.")
_FcmLinkEnd2PortWwn_Type = FcNameIdOrZero
_FcmLinkEnd2PortWwn_Object = MibTableColumn
fcmLinkEnd2PortWwn = _FcmLinkEnd2PortWwn_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 10, 1, 7),
    _FcmLinkEnd2PortWwn_Type()
)
fcmLinkEnd2PortWwn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmLinkEnd2PortWwn.setStatus("current")
if mibBuilder.loadTexts:
    fcmLinkEnd2PortWwn.setDescription("The port WWN of end2, or the zero-length string if unknown.")
_FcmLinkEnd2AgentAddress_Type = SnmpAdminString
_FcmLinkEnd2AgentAddress_Object = MibTableColumn
fcmLinkEnd2AgentAddress = _FcmLinkEnd2AgentAddress_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 10, 1, 8),
    _FcmLinkEnd2AgentAddress_Type()
)
fcmLinkEnd2AgentAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmLinkEnd2AgentAddress.setStatus("current")
if mibBuilder.loadTexts:
    fcmLinkEnd2AgentAddress.setReference("FC-GS-3, section 6.1.2.1.7")
if mibBuilder.loadTexts:
    fcmLinkEnd2AgentAddress.setDescription("The address of the management agent for the Fibre Channel Interconnect Element or Platform of which end2 is a part. The GS-4 specification provides some information about management agents. If the address is unknown, the value of this object is the zero-length string.")
_FcmLinkEnd2PortType_Type = FcPortType
_FcmLinkEnd2PortType_Object = MibTableColumn
fcmLinkEnd2PortType = _FcmLinkEnd2PortType_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 10, 1, 9),
    _FcmLinkEnd2PortType_Type()
)
fcmLinkEnd2PortType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmLinkEnd2PortType.setStatus("current")
if mibBuilder.loadTexts:
    fcmLinkEnd2PortType.setReference("FC-GS-3, section 6.1.2.2.2")
if mibBuilder.loadTexts:
    fcmLinkEnd2PortType.setDescription("The port type of end2.")
_FcmLinkEnd2UnitType_Type = FcUnitFunctions
_FcmLinkEnd2UnitType_Object = MibTableColumn
fcmLinkEnd2UnitType = _FcmLinkEnd2UnitType_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 10, 1, 10),
    _FcmLinkEnd2UnitType_Type()
)
fcmLinkEnd2UnitType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmLinkEnd2UnitType.setStatus("current")
if mibBuilder.loadTexts:
    fcmLinkEnd2UnitType.setReference("FC-GS-3, sections 6.1.2.1.2 and 6.1.2.3.2")
if mibBuilder.loadTexts:
    fcmLinkEnd2UnitType.setDescription("The type of/function(s) performed by the Fibre Channel Interconnect Element or Platform of which end2 is a part.")
_FcmLinkEnd2FcAddressId_Type = FcAddressIdOrZero
_FcmLinkEnd2FcAddressId_Object = MibTableColumn
fcmLinkEnd2FcAddressId = _FcmLinkEnd2FcAddressId_Object(
    (1, 3, 6, 1, 2, 1, 10, 56, 1, 10, 1, 11),
    _FcmLinkEnd2FcAddressId_Type()
)
fcmLinkEnd2FcAddressId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcmLinkEnd2FcAddressId.setStatus("current")
if mibBuilder.loadTexts:
    fcmLinkEnd2FcAddressId.setDescription("The Fibre Channel Address ID of end2, or the zero-length string if unknown.")
_FcmgmtNotifications_ObjectIdentity = ObjectIdentity
fcmgmtNotifications = _FcmgmtNotifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 56, 2)
)
_FcmgmtNotifPrefix_ObjectIdentity = ObjectIdentity
fcmgmtNotifPrefix = _FcmgmtNotifPrefix_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 56, 2, 0)
)
_FcmgmtConformance_ObjectIdentity = ObjectIdentity
fcmgmtConformance = _FcmgmtConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 56, 3)
)
_FcmgmtCompliances_ObjectIdentity = ObjectIdentity
fcmgmtCompliances = _FcmgmtCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 56, 3, 1)
)
_FcmgmtGroups_ObjectIdentity = ObjectIdentity
fcmgmtGroups = _FcmgmtGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 56, 3, 2)
)
fcmPortEntry.registerAugmentions(
    ("FC-MGMT-MIB",
     "fcmPortStatsEntry")
)
fcmPortStatsEntry.setIndexNames(*fcmPortEntry.getIndexNames())
fcmPortEntry.registerAugmentions(
    ("FC-MGMT-MIB",
     "fcmPortLcStatsEntry")
)
fcmPortLcStatsEntry.setIndexNames(*fcmPortEntry.getIndexNames())
fcmPortEntry.registerAugmentions(
    ("FC-MGMT-MIB",
     "fcmPortErrorsEntry")
)
fcmPortErrorsEntry.setIndexNames(*fcmPortEntry.getIndexNames())

# Managed Objects groups

fcmInstanceBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 56, 3, 2, 1)
)
fcmInstanceBasicGroup.setObjects(
      *(("FC-MGMT-MIB", "fcmInstanceWwn"),
        ("FC-MGMT-MIB", "fcmInstanceFunctions"),
        ("FC-MGMT-MIB", "fcmInstancePhysicalIndex"),
        ("FC-MGMT-MIB", "fcmInstanceSoftwareIndex"),
        ("FC-MGMT-MIB", "fcmInstanceStatus"),
        ("FC-MGMT-MIB", "fcmInstanceTextName"),
        ("FC-MGMT-MIB", "fcmInstanceDescr"),
        ("FC-MGMT-MIB", "fcmInstanceFabricId"))
)
if mibBuilder.loadTexts:
    fcmInstanceBasicGroup.setStatus("current")
if mibBuilder.loadTexts:
    fcmInstanceBasicGroup.setDescription("Basic information about Fibre Channel managed instances.")

fcmSwitchBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 56, 3, 2, 2)
)
fcmSwitchBasicGroup.setObjects(
      *(("FC-MGMT-MIB", "fcmSwitchDomainId"),
        ("FC-MGMT-MIB", "fcmSwitchPrincipal"),
        ("FC-MGMT-MIB", "fcmSwitchWWN"))
)
if mibBuilder.loadTexts:
    fcmSwitchBasicGroup.setStatus("current")
if mibBuilder.loadTexts:
    fcmSwitchBasicGroup.setDescription("Basic information about Fibre Channel switches.")

fcmPortBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 56, 3, 2, 3)
)
fcmPortBasicGroup.setObjects(
      *(("FC-MGMT-MIB", "fcmPortInstanceIndex"),
        ("FC-MGMT-MIB", "fcmPortWwn"),
        ("FC-MGMT-MIB", "fcmPortNodeWwn"),
        ("FC-MGMT-MIB", "fcmPortAdminType"),
        ("FC-MGMT-MIB", "fcmPortOperType"),
        ("FC-MGMT-MIB", "fcmPortFcCapClass"),
        ("FC-MGMT-MIB", "fcmPortFcOperClass"),
        ("FC-MGMT-MIB", "fcmPortTransmitterType"),
        ("FC-MGMT-MIB", "fcmPortConnectorType"),
        ("FC-MGMT-MIB", "fcmPortSerialNumber"),
        ("FC-MGMT-MIB", "fcmPortPhysicalNumber"),
        ("FC-MGMT-MIB", "fcmPortAdminSpeed"),
        ("FC-MGMT-MIB", "fcmPortCapProtocols"),
        ("FC-MGMT-MIB", "fcmPortOperProtocols"))
)
if mibBuilder.loadTexts:
    fcmPortBasicGroup.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortBasicGroup.setDescription("Basic information about Fibre Channel ports.")

fcmPortStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 56, 3, 2, 4)
)
fcmPortStatsGroup.setObjects(
      *(("FC-MGMT-MIB", "fcmPortBBCreditZeros"),
        ("FC-MGMT-MIB", "fcmPortFullInputBuffers"))
)
if mibBuilder.loadTexts:
    fcmPortStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortStatsGroup.setDescription("Traffic statistics, which are not specific to any one class of service, for Fibre Channel ports.")

fcmPortClass23StatsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 56, 3, 2, 5)
)
fcmPortClass23StatsGroup.setObjects(
      *(("FC-MGMT-MIB", "fcmPortClass2RxFrames"),
        ("FC-MGMT-MIB", "fcmPortClass2RxOctets"),
        ("FC-MGMT-MIB", "fcmPortClass2TxFrames"),
        ("FC-MGMT-MIB", "fcmPortClass2TxOctets"),
        ("FC-MGMT-MIB", "fcmPortClass2Discards"),
        ("FC-MGMT-MIB", "fcmPortClass2RxFbsyFrames"),
        ("FC-MGMT-MIB", "fcmPortClass2RxPbsyFrames"),
        ("FC-MGMT-MIB", "fcmPortClass2RxFrjtFrames"),
        ("FC-MGMT-MIB", "fcmPortClass2RxPrjtFrames"),
        ("FC-MGMT-MIB", "fcmPortClass2TxFbsyFrames"),
        ("FC-MGMT-MIB", "fcmPortClass2TxPbsyFrames"),
        ("FC-MGMT-MIB", "fcmPortClass2TxFrjtFrames"),
        ("FC-MGMT-MIB", "fcmPortClass2TxPrjtFrames"),
        ("FC-MGMT-MIB", "fcmPortClass3RxFrames"),
        ("FC-MGMT-MIB", "fcmPortClass3RxOctets"),
        ("FC-MGMT-MIB", "fcmPortClass3TxFrames"),
        ("FC-MGMT-MIB", "fcmPortClass3TxOctets"),
        ("FC-MGMT-MIB", "fcmPortClass3Discards"))
)
if mibBuilder.loadTexts:
    fcmPortClass23StatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClass23StatsGroup.setDescription("Traffic statistics for Class 2 and Class 3 traffic on Fibre Channel ports.")

fcmPortClassFStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 56, 3, 2, 6)
)
fcmPortClassFStatsGroup.setObjects(
      *(("FC-MGMT-MIB", "fcmPortClassFRxFrames"),
        ("FC-MGMT-MIB", "fcmPortClassFRxOctets"),
        ("FC-MGMT-MIB", "fcmPortClassFTxFrames"),
        ("FC-MGMT-MIB", "fcmPortClassFTxOctets"),
        ("FC-MGMT-MIB", "fcmPortClassFDiscards"))
)
if mibBuilder.loadTexts:
    fcmPortClassFStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortClassFStatsGroup.setDescription("Traffic statistics for Class F traffic on Fibre Channel ports.")

fcmPortLcStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 56, 3, 2, 7)
)
fcmPortLcStatsGroup.setObjects(
      *(("FC-MGMT-MIB", "fcmPortLcBBCreditZeros"),
        ("FC-MGMT-MIB", "fcmPortLcFullInputBuffers"),
        ("FC-MGMT-MIB", "fcmPortLcClass2RxFrames"),
        ("FC-MGMT-MIB", "fcmPortLcClass2RxOctets"),
        ("FC-MGMT-MIB", "fcmPortLcClass2TxFrames"),
        ("FC-MGMT-MIB", "fcmPortLcClass2TxOctets"),
        ("FC-MGMT-MIB", "fcmPortLcClass2Discards"),
        ("FC-MGMT-MIB", "fcmPortLcClass3Discards"),
        ("FC-MGMT-MIB", "fcmPortLcClass3RxFrames"),
        ("FC-MGMT-MIB", "fcmPortLcClass3RxOctets"),
        ("FC-MGMT-MIB", "fcmPortLcClass3TxFrames"),
        ("FC-MGMT-MIB", "fcmPortLcClass3TxOctets"),
        ("FC-MGMT-MIB", "fcmPortLcClass2RxFbsyFrames"),
        ("FC-MGMT-MIB", "fcmPortLcClass2RxPbsyFrames"),
        ("FC-MGMT-MIB", "fcmPortLcClass2RxFrjtFrames"),
        ("FC-MGMT-MIB", "fcmPortLcClass2RxPrjtFrames"),
        ("FC-MGMT-MIB", "fcmPortLcClass2TxFbsyFrames"),
        ("FC-MGMT-MIB", "fcmPortLcClass2TxPbsyFrames"),
        ("FC-MGMT-MIB", "fcmPortLcClass2TxFrjtFrames"),
        ("FC-MGMT-MIB", "fcmPortLcClass2TxPrjtFrames"))
)
if mibBuilder.loadTexts:
    fcmPortLcStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortLcStatsGroup.setDescription("Low-capacity (32-bit) statistics for Fibre Channel ports.")

fcmPortErrorsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 56, 3, 2, 8)
)
fcmPortErrorsGroup.setObjects(
      *(("FC-MGMT-MIB", "fcmPortRxLinkResets"),
        ("FC-MGMT-MIB", "fcmPortTxLinkResets"),
        ("FC-MGMT-MIB", "fcmPortLinkResets"),
        ("FC-MGMT-MIB", "fcmPortRxOfflineSequences"),
        ("FC-MGMT-MIB", "fcmPortTxOfflineSequences"),
        ("FC-MGMT-MIB", "fcmPortLinkFailures"),
        ("FC-MGMT-MIB", "fcmPortLossofSynchs"),
        ("FC-MGMT-MIB", "fcmPortLossofSignals"),
        ("FC-MGMT-MIB", "fcmPortPrimSeqProtocolErrors"),
        ("FC-MGMT-MIB", "fcmPortInvalidTxWords"),
        ("FC-MGMT-MIB", "fcmPortInvalidCRCs"),
        ("FC-MGMT-MIB", "fcmPortInvalidOrderedSets"),
        ("FC-MGMT-MIB", "fcmPortFrameTooLongs"),
        ("FC-MGMT-MIB", "fcmPortTruncatedFrames"),
        ("FC-MGMT-MIB", "fcmPortAddressErrors"),
        ("FC-MGMT-MIB", "fcmPortDelimiterErrors"),
        ("FC-MGMT-MIB", "fcmPortEncodingDisparityErrors"),
        ("FC-MGMT-MIB", "fcmPortOtherErrors"))
)
if mibBuilder.loadTexts:
    fcmPortErrorsGroup.setStatus("current")
if mibBuilder.loadTexts:
    fcmPortErrorsGroup.setDescription("Error statistics for Fibre Channel ports.")

fcmSwitchPortGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 56, 3, 2, 9)
)
fcmSwitchPortGroup.setObjects(
      *(("FC-MGMT-MIB", "fcmFxPortRatov"),
        ("FC-MGMT-MIB", "fcmFxPortEdtov"),
        ("FC-MGMT-MIB", "fcmFxPortRttov"),
        ("FC-MGMT-MIB", "fcmFxPortHoldTime"),
        ("FC-MGMT-MIB", "fcmFxPortCapBbCreditMax"),
        ("FC-MGMT-MIB", "fcmFxPortCapBbCreditMin"),
        ("FC-MGMT-MIB", "fcmFxPortCapDataFieldSizeMax"),
        ("FC-MGMT-MIB", "fcmFxPortCapDataFieldSizeMin"),
        ("FC-MGMT-MIB", "fcmFxPortCapClass2SeqDeliv"),
        ("FC-MGMT-MIB", "fcmFxPortCapClass3SeqDeliv"),
        ("FC-MGMT-MIB", "fcmFxPortCapHoldTimeMax"),
        ("FC-MGMT-MIB", "fcmFxPortCapHoldTimeMin"),
        ("FC-MGMT-MIB", "fcmISPortClassFCredit"),
        ("FC-MGMT-MIB", "fcmISPortClassFDataFieldSize"))
)
if mibBuilder.loadTexts:
    fcmSwitchPortGroup.setStatus("current")
if mibBuilder.loadTexts:
    fcmSwitchPortGroup.setDescription("Information about ports on a Fibre Channel switch.")

fcmSwitchLoginGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 56, 3, 2, 10)
)
fcmSwitchLoginGroup.setObjects(
      *(("FC-MGMT-MIB", "fcmFLoginPortWwn"),
        ("FC-MGMT-MIB", "fcmFLoginNodeWwn"),
        ("FC-MGMT-MIB", "fcmFLoginBbCreditModel"),
        ("FC-MGMT-MIB", "fcmFLoginBbCredit"),
        ("FC-MGMT-MIB", "fcmFLoginClassesAgreed"),
        ("FC-MGMT-MIB", "fcmFLoginClass2SeqDelivAgreed"),
        ("FC-MGMT-MIB", "fcmFLoginClass2DataFieldSize"),
        ("FC-MGMT-MIB", "fcmFLoginClass3SeqDelivAgreed"),
        ("FC-MGMT-MIB", "fcmFLoginClass3DataFieldSize"))
)
if mibBuilder.loadTexts:
    fcmSwitchLoginGroup.setStatus("current")
if mibBuilder.loadTexts:
    fcmSwitchLoginGroup.setDescription("Information known to a Fibre Channel switch about attached/logged-in Nx_Ports.")

fcmLinkBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 56, 3, 2, 11)
)
fcmLinkBasicGroup.setObjects(
      *(("FC-MGMT-MIB", "fcmLinkEnd1NodeWwn"),
        ("FC-MGMT-MIB", "fcmLinkEnd1PhysPortNumber"),
        ("FC-MGMT-MIB", "fcmLinkEnd1PortWwn"),
        ("FC-MGMT-MIB", "fcmLinkEnd2NodeWwn"),
        ("FC-MGMT-MIB", "fcmLinkEnd2PhysPortNumber"),
        ("FC-MGMT-MIB", "fcmLinkEnd2PortWwn"),
        ("FC-MGMT-MIB", "fcmLinkEnd2AgentAddress"),
        ("FC-MGMT-MIB", "fcmLinkEnd2PortType"),
        ("FC-MGMT-MIB", "fcmLinkEnd2UnitType"),
        ("FC-MGMT-MIB", "fcmLinkEnd2FcAddressId"))
)
if mibBuilder.loadTexts:
    fcmLinkBasicGroup.setStatus("current")
if mibBuilder.loadTexts:
    fcmLinkBasicGroup.setDescription("Information about Fibre Channel links.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

fcmgmtCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 56, 3, 1, 1)
)
fcmgmtCompliance.setObjects(
      *(("FC-MGMT-MIB", "fcmInstanceBasicGroup"),
        ("FC-MGMT-MIB", "fcmPortBasicGroup"),
        ("FC-MGMT-MIB", "fcmPortErrorsGroup"),
        ("FC-MGMT-MIB", "fcmPortStatsGroup"),
        ("FC-MGMT-MIB", "fcmPortClass23StatsGroup"),
        ("FC-MGMT-MIB", "fcmPortClassFStatsGroup"),
        ("FC-MGMT-MIB", "fcmPortLcStatsGroup"),
        ("FC-MGMT-MIB", "fcmSwitchBasicGroup"),
        ("FC-MGMT-MIB", "fcmSwitchPortGroup"),
        ("FC-MGMT-MIB", "fcmSwitchLoginGroup"),
        ("FC-MGMT-MIB", "fcmLinkBasicGroup"))
)
if mibBuilder.loadTexts:
    fcmgmtCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    fcmgmtCompliance.setDescription("Describes the requirements for compliance to this Fibre Channel Management MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "FC-MGMT-MIB",
    **{"FcNameIdOrZero": FcNameIdOrZero,
       "FcAddressIdOrZero": FcAddressIdOrZero,
       "FcDomainIdOrZero": FcDomainIdOrZero,
       "FcPortType": FcPortType,
       "FcClasses": FcClasses,
       "FcBbCredit": FcBbCredit,
       "FcBbCreditModel": FcBbCreditModel,
       "FcDataFieldSize": FcDataFieldSize,
       "FcUnitFunctions": FcUnitFunctions,
       "fcMgmtMIB": fcMgmtMIB,
       "fcmgmtObjects": fcmgmtObjects,
       "fcmInstanceTable": fcmInstanceTable,
       "fcmInstanceEntry": fcmInstanceEntry,
       "fcmInstanceIndex": fcmInstanceIndex,
       "fcmInstanceWwn": fcmInstanceWwn,
       "fcmInstanceFunctions": fcmInstanceFunctions,
       "fcmInstancePhysicalIndex": fcmInstancePhysicalIndex,
       "fcmInstanceSoftwareIndex": fcmInstanceSoftwareIndex,
       "fcmInstanceStatus": fcmInstanceStatus,
       "fcmInstanceTextName": fcmInstanceTextName,
       "fcmInstanceDescr": fcmInstanceDescr,
       "fcmInstanceFabricId": fcmInstanceFabricId,
       "fcmSwitchTable": fcmSwitchTable,
       "fcmSwitchEntry": fcmSwitchEntry,
       "fcmSwitchIndex": fcmSwitchIndex,
       "fcmSwitchDomainId": fcmSwitchDomainId,
       "fcmSwitchPrincipal": fcmSwitchPrincipal,
       "fcmSwitchWWN": fcmSwitchWWN,
       "fcmPortTable": fcmPortTable,
       "fcmPortEntry": fcmPortEntry,
       "fcmPortInstanceIndex": fcmPortInstanceIndex,
       "fcmPortWwn": fcmPortWwn,
       "fcmPortNodeWwn": fcmPortNodeWwn,
       "fcmPortAdminType": fcmPortAdminType,
       "fcmPortOperType": fcmPortOperType,
       "fcmPortFcCapClass": fcmPortFcCapClass,
       "fcmPortFcOperClass": fcmPortFcOperClass,
       "fcmPortTransmitterType": fcmPortTransmitterType,
       "fcmPortConnectorType": fcmPortConnectorType,
       "fcmPortSerialNumber": fcmPortSerialNumber,
       "fcmPortPhysicalNumber": fcmPortPhysicalNumber,
       "fcmPortAdminSpeed": fcmPortAdminSpeed,
       "fcmPortCapProtocols": fcmPortCapProtocols,
       "fcmPortOperProtocols": fcmPortOperProtocols,
       "fcmPortStatsTable": fcmPortStatsTable,
       "fcmPortStatsEntry": fcmPortStatsEntry,
       "fcmPortBBCreditZeros": fcmPortBBCreditZeros,
       "fcmPortFullInputBuffers": fcmPortFullInputBuffers,
       "fcmPortClass2RxFrames": fcmPortClass2RxFrames,
       "fcmPortClass2RxOctets": fcmPortClass2RxOctets,
       "fcmPortClass2TxFrames": fcmPortClass2TxFrames,
       "fcmPortClass2TxOctets": fcmPortClass2TxOctets,
       "fcmPortClass2Discards": fcmPortClass2Discards,
       "fcmPortClass2RxFbsyFrames": fcmPortClass2RxFbsyFrames,
       "fcmPortClass2RxPbsyFrames": fcmPortClass2RxPbsyFrames,
       "fcmPortClass2RxFrjtFrames": fcmPortClass2RxFrjtFrames,
       "fcmPortClass2RxPrjtFrames": fcmPortClass2RxPrjtFrames,
       "fcmPortClass2TxFbsyFrames": fcmPortClass2TxFbsyFrames,
       "fcmPortClass2TxPbsyFrames": fcmPortClass2TxPbsyFrames,
       "fcmPortClass2TxFrjtFrames": fcmPortClass2TxFrjtFrames,
       "fcmPortClass2TxPrjtFrames": fcmPortClass2TxPrjtFrames,
       "fcmPortClass3RxFrames": fcmPortClass3RxFrames,
       "fcmPortClass3RxOctets": fcmPortClass3RxOctets,
       "fcmPortClass3TxFrames": fcmPortClass3TxFrames,
       "fcmPortClass3TxOctets": fcmPortClass3TxOctets,
       "fcmPortClass3Discards": fcmPortClass3Discards,
       "fcmPortClassFRxFrames": fcmPortClassFRxFrames,
       "fcmPortClassFRxOctets": fcmPortClassFRxOctets,
       "fcmPortClassFTxFrames": fcmPortClassFTxFrames,
       "fcmPortClassFTxOctets": fcmPortClassFTxOctets,
       "fcmPortClassFDiscards": fcmPortClassFDiscards,
       "fcmPortLcStatsTable": fcmPortLcStatsTable,
       "fcmPortLcStatsEntry": fcmPortLcStatsEntry,
       "fcmPortLcBBCreditZeros": fcmPortLcBBCreditZeros,
       "fcmPortLcFullInputBuffers": fcmPortLcFullInputBuffers,
       "fcmPortLcClass2RxFrames": fcmPortLcClass2RxFrames,
       "fcmPortLcClass2RxOctets": fcmPortLcClass2RxOctets,
       "fcmPortLcClass2TxFrames": fcmPortLcClass2TxFrames,
       "fcmPortLcClass2TxOctets": fcmPortLcClass2TxOctets,
       "fcmPortLcClass2Discards": fcmPortLcClass2Discards,
       "fcmPortLcClass2RxFbsyFrames": fcmPortLcClass2RxFbsyFrames,
       "fcmPortLcClass2RxPbsyFrames": fcmPortLcClass2RxPbsyFrames,
       "fcmPortLcClass2RxFrjtFrames": fcmPortLcClass2RxFrjtFrames,
       "fcmPortLcClass2RxPrjtFrames": fcmPortLcClass2RxPrjtFrames,
       "fcmPortLcClass2TxFbsyFrames": fcmPortLcClass2TxFbsyFrames,
       "fcmPortLcClass2TxPbsyFrames": fcmPortLcClass2TxPbsyFrames,
       "fcmPortLcClass2TxFrjtFrames": fcmPortLcClass2TxFrjtFrames,
       "fcmPortLcClass2TxPrjtFrames": fcmPortLcClass2TxPrjtFrames,
       "fcmPortLcClass3RxFrames": fcmPortLcClass3RxFrames,
       "fcmPortLcClass3RxOctets": fcmPortLcClass3RxOctets,
       "fcmPortLcClass3TxFrames": fcmPortLcClass3TxFrames,
       "fcmPortLcClass3TxOctets": fcmPortLcClass3TxOctets,
       "fcmPortLcClass3Discards": fcmPortLcClass3Discards,
       "fcmPortErrorsTable": fcmPortErrorsTable,
       "fcmPortErrorsEntry": fcmPortErrorsEntry,
       "fcmPortRxLinkResets": fcmPortRxLinkResets,
       "fcmPortTxLinkResets": fcmPortTxLinkResets,
       "fcmPortLinkResets": fcmPortLinkResets,
       "fcmPortRxOfflineSequences": fcmPortRxOfflineSequences,
       "fcmPortTxOfflineSequences": fcmPortTxOfflineSequences,
       "fcmPortLinkFailures": fcmPortLinkFailures,
       "fcmPortLossofSynchs": fcmPortLossofSynchs,
       "fcmPortLossofSignals": fcmPortLossofSignals,
       "fcmPortPrimSeqProtocolErrors": fcmPortPrimSeqProtocolErrors,
       "fcmPortInvalidTxWords": fcmPortInvalidTxWords,
       "fcmPortInvalidCRCs": fcmPortInvalidCRCs,
       "fcmPortInvalidOrderedSets": fcmPortInvalidOrderedSets,
       "fcmPortFrameTooLongs": fcmPortFrameTooLongs,
       "fcmPortTruncatedFrames": fcmPortTruncatedFrames,
       "fcmPortAddressErrors": fcmPortAddressErrors,
       "fcmPortDelimiterErrors": fcmPortDelimiterErrors,
       "fcmPortEncodingDisparityErrors": fcmPortEncodingDisparityErrors,
       "fcmPortOtherErrors": fcmPortOtherErrors,
       "fcmFxPortTable": fcmFxPortTable,
       "fcmFxPortEntry": fcmFxPortEntry,
       "fcmFxPortRatov": fcmFxPortRatov,
       "fcmFxPortEdtov": fcmFxPortEdtov,
       "fcmFxPortRttov": fcmFxPortRttov,
       "fcmFxPortHoldTime": fcmFxPortHoldTime,
       "fcmFxPortCapBbCreditMax": fcmFxPortCapBbCreditMax,
       "fcmFxPortCapBbCreditMin": fcmFxPortCapBbCreditMin,
       "fcmFxPortCapDataFieldSizeMax": fcmFxPortCapDataFieldSizeMax,
       "fcmFxPortCapDataFieldSizeMin": fcmFxPortCapDataFieldSizeMin,
       "fcmFxPortCapClass2SeqDeliv": fcmFxPortCapClass2SeqDeliv,
       "fcmFxPortCapClass3SeqDeliv": fcmFxPortCapClass3SeqDeliv,
       "fcmFxPortCapHoldTimeMax": fcmFxPortCapHoldTimeMax,
       "fcmFxPortCapHoldTimeMin": fcmFxPortCapHoldTimeMin,
       "fcmISPortTable": fcmISPortTable,
       "fcmISPortEntry": fcmISPortEntry,
       "fcmISPortClassFCredit": fcmISPortClassFCredit,
       "fcmISPortClassFDataFieldSize": fcmISPortClassFDataFieldSize,
       "fcmFLoginTable": fcmFLoginTable,
       "fcmFLoginEntry": fcmFLoginEntry,
       "fcmFLoginNxPortIndex": fcmFLoginNxPortIndex,
       "fcmFLoginPortWwn": fcmFLoginPortWwn,
       "fcmFLoginNodeWwn": fcmFLoginNodeWwn,
       "fcmFLoginBbCreditModel": fcmFLoginBbCreditModel,
       "fcmFLoginBbCredit": fcmFLoginBbCredit,
       "fcmFLoginClassesAgreed": fcmFLoginClassesAgreed,
       "fcmFLoginClass2SeqDelivAgreed": fcmFLoginClass2SeqDelivAgreed,
       "fcmFLoginClass2DataFieldSize": fcmFLoginClass2DataFieldSize,
       "fcmFLoginClass3SeqDelivAgreed": fcmFLoginClass3SeqDelivAgreed,
       "fcmFLoginClass3DataFieldSize": fcmFLoginClass3DataFieldSize,
       "fcmLinkTable": fcmLinkTable,
       "fcmLinkEntry": fcmLinkEntry,
       "fcmLinkIndex": fcmLinkIndex,
       "fcmLinkEnd1NodeWwn": fcmLinkEnd1NodeWwn,
       "fcmLinkEnd1PhysPortNumber": fcmLinkEnd1PhysPortNumber,
       "fcmLinkEnd1PortWwn": fcmLinkEnd1PortWwn,
       "fcmLinkEnd2NodeWwn": fcmLinkEnd2NodeWwn,
       "fcmLinkEnd2PhysPortNumber": fcmLinkEnd2PhysPortNumber,
       "fcmLinkEnd2PortWwn": fcmLinkEnd2PortWwn,
       "fcmLinkEnd2AgentAddress": fcmLinkEnd2AgentAddress,
       "fcmLinkEnd2PortType": fcmLinkEnd2PortType,
       "fcmLinkEnd2UnitType": fcmLinkEnd2UnitType,
       "fcmLinkEnd2FcAddressId": fcmLinkEnd2FcAddressId,
       "fcmgmtNotifications": fcmgmtNotifications,
       "fcmgmtNotifPrefix": fcmgmtNotifPrefix,
       "fcmgmtConformance": fcmgmtConformance,
       "fcmgmtCompliances": fcmgmtCompliances,
       "fcmgmtCompliance": fcmgmtCompliance,
       "fcmgmtGroups": fcmgmtGroups,
       "fcmInstanceBasicGroup": fcmInstanceBasicGroup,
       "fcmSwitchBasicGroup": fcmSwitchBasicGroup,
       "fcmPortBasicGroup": fcmPortBasicGroup,
       "fcmPortStatsGroup": fcmPortStatsGroup,
       "fcmPortClass23StatsGroup": fcmPortClass23StatsGroup,
       "fcmPortClassFStatsGroup": fcmPortClassFStatsGroup,
       "fcmPortLcStatsGroup": fcmPortLcStatsGroup,
       "fcmPortErrorsGroup": fcmPortErrorsGroup,
       "fcmSwitchPortGroup": fcmSwitchPortGroup,
       "fcmSwitchLoginGroup": fcmSwitchLoginGroup,
       "fcmLinkBasicGroup": fcmLinkBasicGroup}
)
