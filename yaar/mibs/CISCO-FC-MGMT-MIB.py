# SNMP MIB module (CISCO-FC-MGMT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FC-MGMT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:17:48 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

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

ciscoFcMgmtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999)
)
if mibBuilder.loadTexts:
    ciscoFcMgmtMIB.setRevisions(
        ("2002-09-12 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoFcMgmtMIB.setLastUpdated("200209120000Z")
if mibBuilder.loadTexts:
    ciscoFcMgmtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoFcMgmtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-dwdm@cisco.com")
if mibBuilder.loadTexts:
    ciscoFcMgmtMIB.setDescription("This module defines management information specific to Fibre Channel-attached devices. This module is an adaptation of IETF's IPS working group's draft, draft-ietf-ips-fcmgmt-mib-02")


# Types definitions


# TEXTUAL-CONVENTIONS



class CfcmFcNameIdOrZero(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(8, 8),
        ValueSizeConstraint(16, 16),
    )

    if mibBuilder.loadTexts:
        description = "The World Wide Name (WWN) associated with a Fibre Channel (FC) entity. WWNs were initially defined as 64-bits in length. The latest definition (for future use) is 128-bits long. The zero-length string value is used in circumstances where the WWN is unassigned/unknown."


class CfcmFcAddressId(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(3, 3),
    )

    if mibBuilder.loadTexts:
        description = "A Fibre Channel Address ID, a 24-bit value unique within the address space of a Fabric."


class CfcmDomainIdOrZero(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 239),
    )

    if mibBuilder.loadTexts:
        description = "The Domain Id (of a FC switch), or zero if no Domain Id has been assigned."


class CfcmFcPortType(TextualConvention, Integer32):
    status = "current"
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
          ("dynamic", 3),
          ("nPort", 4),
          ("nlPort", 5),
          ("fPort", 6),
          ("flPort", 7),
          ("ePort", 8),
          ("bPort", 9))
    )

    if mibBuilder.loadTexts:
        description = "The type of a Fibre Channel port, being one of the types described below. unknown - Fibre Channel port type is not known. other - the port type is something other than the ones described below. dynamic - the port could be one of the below port types and this varies dynamically. nPort - Any port on a node device, e.g., a disk, PC, etc. that is directly attached to a Fabric port. (Refer FC-PH, FC-FS). nlPort - An 'nPort' that also has arbitrated loop capabilities. (Refer FC-AL-2). fPort - A port on a fibre channel fabric. (Refer FC-PH, FC-FS). flPort - A 'fPort' that also has arbitrated loop capabilities. (Refer FC-AL-2). ePort - A fabric expansion port which attaches to another 'ePort' or 'bPort' to create an Inter-Switch Link. (Refer FC-SW-2). bPort - A bridge port on a device that implements FC-BBW and connects to an E_port on a switch. (Refer FC-BB)."


class CfcmFcClasses(TextualConvention, Bits):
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


class CfcmFcBbCredit(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32767),
    )

    if mibBuilder.loadTexts:
        description = "The buffer-to-buffer credit of an FC port. i.e., the number of frames a FC device can receive at a time without causing a buffer overrun condition."


class CfcmFcBbCreditModel(TextualConvention, Integer32):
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


class CfcmFcDataFieldSize(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(128, 2112),
    )

    if mibBuilder.loadTexts:
        description = "The Receive Data Field Size associated with an FC port."


class CfcmFcUnitFunctions(TextualConvention, Bits):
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
          ("wdmux", 9))
    )
    if mibBuilder.loadTexts:
        description = "A set of functions that a Fibre Channel Interconnect Element or Platform might perform. A value with no bits set, indicates the function(s) are unknown. The individual bits have the following meanings: other - none of the following. hub - a device that interconnects L_Ports, but does not operate as an FL_Port. switch - a fabric element conforming to the Fibre Channel switch fabric set of standards (e.g., FC-SW, FC-SW-2). bridge - a device that encapsulates Fibre Channel frames within another protocol (e.g., FC-BB, FC-BB-2). gateway - a device that converts an FC-4 to another protocol (e.g., FCP to iSCSI). host - a computer system that provides end users services such as computation and storage access. storageSubsys - an integrated collection of storage controllers, storage devices, and necessary software, that provides storage services to one or more hosts. storageAccessDev - a device that provides storage management and access for heterogeneous hosts and heterogeneous devices (e.g., medium changer). nas - a device that connects to a network and provides file access services. wdmux - a device that modulates/demodulates each of several data streams (e.g., Fibre Channel protocol data streams) onto/from a different part of the light spectrum in an optical fiber."


class CfcmPhysicalIndexOrZero(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "The index value for a physical entity's row in the Entity MIB's entPhysicalTable. A zero value indicates that no row in the entPhysicalTable is applicable."
    if mibBuilder.loadTexts:
        reference = "entPhysicalTable is defined in the Entity MIB, RFC 2737."


class CfcmHrSWInstalledIndexOrZero(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "The index value for a software module's row in the Host Resources MIB's hrSWInstalledTable. A zero value indicates that no row in the hrSWInstalledTable is applicable."
    if mibBuilder.loadTexts:
        reference = "hrSWInstalledTable is defined in the Host Resources MIB, RFC 2790."


class CfcmMilliSeconds(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "Time units in milliseconds."


class CfcmMicroSeconds(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "Time units in microseconds."


# MIB Managed Objects in the order of their OIDs

_CfcmgmtObjects_ObjectIdentity = ObjectIdentity
cfcmgmtObjects = _CfcmgmtObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1)
)
_CfcmInstanceTable_Object = MibTable
cfcmInstanceTable = _CfcmInstanceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 1)
)
if mibBuilder.loadTexts:
    cfcmInstanceTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcmInstanceTable.setDescription("Information about the local Fibre Channel management instances.")
_CfcmInstanceEntry_Object = MibTableRow
cfcmInstanceEntry = _CfcmInstanceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 1, 1)
)
cfcmInstanceEntry.setIndexNames(
    (0, "CISCO-FC-MGMT-MIB", "cfcmInstanceIndex"),
)
if mibBuilder.loadTexts:
    cfcmInstanceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcmInstanceEntry.setDescription("A list of attributes for a particular local Fibre Channel management instance.")


class _CfcmInstanceIndex_Type(Unsigned32):
    """Custom type cfcmInstanceIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CfcmInstanceIndex_Type.__name__ = "Unsigned32"
_CfcmInstanceIndex_Object = MibTableColumn
cfcmInstanceIndex = _CfcmInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 1, 1, 1),
    _CfcmInstanceIndex_Type()
)
cfcmInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfcmInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cfcmInstanceIndex.setDescription("An arbitrary integer value which uniquely identifies this instance amongst all local Fibre Channel management instances. It is mandatory that this value remain constant between restarts of the agent except, in case of certain re- configurations of the local system where it is natural for it to change. It is desirable that this value remain constant across restarts.")
_CfcmInstanceWwn_Type = CfcmFcNameIdOrZero
_CfcmInstanceWwn_Object = MibTableColumn
cfcmInstanceWwn = _CfcmInstanceWwn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 1, 1, 2),
    _CfcmInstanceWwn_Type()
)
cfcmInstanceWwn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmInstanceWwn.setStatus("current")
if mibBuilder.loadTexts:
    cfcmInstanceWwn.setDescription("If the instance has one (or more) WWN(s), then this object contains that (or one of those) WWN(s). If the instance does not have a WWN associated with it, then this object contains the zero-length string.")
_CfcmInstanceFunctions_Type = CfcmFcUnitFunctions
_CfcmInstanceFunctions_Object = MibTableColumn
cfcmInstanceFunctions = _CfcmInstanceFunctions_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 1, 1, 3),
    _CfcmInstanceFunctions_Type()
)
cfcmInstanceFunctions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmInstanceFunctions.setStatus("current")
if mibBuilder.loadTexts:
    cfcmInstanceFunctions.setDescription("One (or more) Fibre Channel unit functions being performed by this instance.")
_CfcmInstancePhysicalIndex_Type = CfcmPhysicalIndexOrZero
_CfcmInstancePhysicalIndex_Object = MibTableColumn
cfcmInstancePhysicalIndex = _CfcmInstancePhysicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 1, 1, 4),
    _CfcmInstancePhysicalIndex_Type()
)
cfcmInstancePhysicalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmInstancePhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    cfcmInstancePhysicalIndex.setReference("entPhysicalIndex is defined in the Entity MIB, RFC 2737.")
if mibBuilder.loadTexts:
    cfcmInstancePhysicalIndex.setDescription("If this management instance corresponds to a physical component (or to a hierarchy of physical components), then this object's value is the value of the entPhysicalIndex of that component (or of the component at the root of that hierarchy). If there is no correspondence to a physical component (or no component which has an entPhysicalIndex value), then the value of this object is zero.")
_CfcmInstanceSoftwareIndex_Type = CfcmHrSWInstalledIndexOrZero
_CfcmInstanceSoftwareIndex_Object = MibTableColumn
cfcmInstanceSoftwareIndex = _CfcmInstanceSoftwareIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 1, 1, 5),
    _CfcmInstanceSoftwareIndex_Type()
)
cfcmInstanceSoftwareIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmInstanceSoftwareIndex.setStatus("current")
if mibBuilder.loadTexts:
    cfcmInstanceSoftwareIndex.setReference("hrSWInstalledIndex is defined in the Host Resources MIB, RFC 2790")
if mibBuilder.loadTexts:
    cfcmInstanceSoftwareIndex.setDescription("If this management instance corresponds to an installed software module, then this object's value is the value of the hrSWInstalledIndex of that module. If there is no correspondence to an installed software module (or no module which has a hrSWInstalledIndex value), then the value of this object is zero.")


class _CfcmInstanceStatus_Type(Integer32):
    """Custom type cfcmInstanceStatus based on Integer32"""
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


_CfcmInstanceStatus_Type.__name__ = "Integer32"
_CfcmInstanceStatus_Object = MibTableColumn
cfcmInstanceStatus = _CfcmInstanceStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 1, 1, 6),
    _CfcmInstanceStatus_Type()
)
cfcmInstanceStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmInstanceStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfcmInstanceStatus.setDescription("Overall status of the Fibre Channel entity/entities managed by this management instance. The value should reflect the most serious status of such entities.")


class _CfcmInstanceTextName_Type(SnmpAdminString):
    """Custom type cfcmInstanceTextName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 79),
    )


_CfcmInstanceTextName_Type.__name__ = "SnmpAdminString"
_CfcmInstanceTextName_Object = MibTableColumn
cfcmInstanceTextName = _CfcmInstanceTextName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 1, 1, 7),
    _CfcmInstanceTextName_Type()
)
cfcmInstanceTextName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfcmInstanceTextName.setStatus("current")
if mibBuilder.loadTexts:
    cfcmInstanceTextName.setDescription("A textual name for this management instance and the Fibre Channel entity/entities that it is managing.")
_CfcmInstanceDescr_Type = SnmpAdminString
_CfcmInstanceDescr_Object = MibTableColumn
cfcmInstanceDescr = _CfcmInstanceDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 1, 1, 8),
    _CfcmInstanceDescr_Type()
)
cfcmInstanceDescr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfcmInstanceDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfcmInstanceDescr.setDescription("A textual description of this management instance and the Fibre Channel entity/entities that it is managing.")
_CfcmInstanceFabricId_Type = CfcmFcNameIdOrZero
_CfcmInstanceFabricId_Object = MibTableColumn
cfcmInstanceFabricId = _CfcmInstanceFabricId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 1, 1, 9),
    _CfcmInstanceFabricId_Type()
)
cfcmInstanceFabricId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmInstanceFabricId.setStatus("current")
if mibBuilder.loadTexts:
    cfcmInstanceFabricId.setDescription("The globally unique Fabric Identifier which identifies the fabric to which the Fibre Channel entity/entities managed by this management instance are connected, or, of which they are a part. This is typically the Node WWN of the principal switch of a Fibre Channel fabric. The zero-length string indicates that the fabric identifier is unknown (or not applicable).")
_CfcmSwitchTable_Object = MibTable
cfcmSwitchTable = _CfcmSwitchTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 2)
)
if mibBuilder.loadTexts:
    cfcmSwitchTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcmSwitchTable.setDescription("A table of information about Fibre Channel switches which are managed by Fibre Channel management instances. Each Fibre Channel management instance can manage one or more Fibre Channel switches.")
_CfcmSwitchEntry_Object = MibTableRow
cfcmSwitchEntry = _CfcmSwitchEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 2, 1)
)
cfcmSwitchEntry.setIndexNames(
    (0, "CISCO-FC-MGMT-MIB", "cfcmInstanceIndex"),
    (0, "CISCO-FC-MGMT-MIB", "cfcmSwitchIndex"),
)
if mibBuilder.loadTexts:
    cfcmSwitchEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcmSwitchEntry.setDescription("Information about a particular Fibre Channel switch which is managed by the management instance given by cfcmInstanceIndex.")


class _CfcmSwitchIndex_Type(Unsigned32):
    """Custom type cfcmSwitchIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CfcmSwitchIndex_Type.__name__ = "Unsigned32"
_CfcmSwitchIndex_Object = MibTableColumn
cfcmSwitchIndex = _CfcmSwitchIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 2, 1, 1),
    _CfcmSwitchIndex_Type()
)
cfcmSwitchIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfcmSwitchIndex.setStatus("current")
if mibBuilder.loadTexts:
    cfcmSwitchIndex.setDescription("An arbitrary integer which uniquely identifies a Fibre Channel switch amongst those managed by one Fibre Channel management instance.")
_CfcmSwitchDomainId_Type = CfcmDomainIdOrZero
_CfcmSwitchDomainId_Object = MibTableColumn
cfcmSwitchDomainId = _CfcmSwitchDomainId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 2, 1, 2),
    _CfcmSwitchDomainId_Type()
)
cfcmSwitchDomainId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfcmSwitchDomainId.setStatus("current")
if mibBuilder.loadTexts:
    cfcmSwitchDomainId.setDescription("The Domain Id of this switch. A value of zero indicates that a switch has not (yet) been assigned a Domain Id.")
_CfcmSwitchPrincipal_Type = TruthValue
_CfcmSwitchPrincipal_Object = MibTableColumn
cfcmSwitchPrincipal = _CfcmSwitchPrincipal_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 2, 1, 3),
    _CfcmSwitchPrincipal_Type()
)
cfcmSwitchPrincipal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmSwitchPrincipal.setStatus("current")
if mibBuilder.loadTexts:
    cfcmSwitchPrincipal.setDescription("An indication of whether this switch is the principal switch within its fabric.")
_CfcmPortTable_Object = MibTable
cfcmPortTable = _CfcmPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 3)
)
if mibBuilder.loadTexts:
    cfcmPortTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortTable.setReference("RFC 2863, The Interfaces Group MIB, June 2000.")
if mibBuilder.loadTexts:
    cfcmPortTable.setDescription("Information about Fibre Channel ports. Each Fibre Channel port is represented by one entry in the IF-MIB's ifTable.")
_CfcmPortEntry_Object = MibTableRow
cfcmPortEntry = _CfcmPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 3, 1)
)
cfcmPortEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cfcmPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortEntry.setDescription("Each entry contains information about a specific port.")


class _CfcmPortInstanceIndex_Type(Unsigned32):
    """Custom type cfcmPortInstanceIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CfcmPortInstanceIndex_Type.__name__ = "Unsigned32"
_CfcmPortInstanceIndex_Object = MibTableColumn
cfcmPortInstanceIndex = _CfcmPortInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 3, 1, 1),
    _CfcmPortInstanceIndex_Type()
)
cfcmPortInstanceIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortInstanceIndex.setDescription("The value of cfcmInstanceIndex by which the Fibre Channel management instance, which manages this port, is identified in the cfcmInstanceTable.")
_CfcmPortWwn_Type = CfcmFcNameIdOrZero
_CfcmPortWwn_Object = MibTableColumn
cfcmPortWwn = _CfcmPortWwn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 3, 1, 2),
    _CfcmPortWwn_Type()
)
cfcmPortWwn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortWwn.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortWwn.setDescription("The World Wide Name of the port, or the zero-length string if the port does not have a WWN.")
_CfcmPortNodeWwn_Type = CfcmFcNameIdOrZero
_CfcmPortNodeWwn_Object = MibTableColumn
cfcmPortNodeWwn = _CfcmPortNodeWwn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 3, 1, 3),
    _CfcmPortNodeWwn_Type()
)
cfcmPortNodeWwn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortNodeWwn.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortNodeWwn.setDescription("The World Wide Name of the Node which contains this port, or the zero-length string if the port does not have a node WWN.")
_CfcmPortAdminType_Type = CfcmFcPortType
_CfcmPortAdminType_Object = MibTableColumn
cfcmPortAdminType = _CfcmPortAdminType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 3, 1, 4),
    _CfcmPortAdminType_Type()
)
cfcmPortAdminType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfcmPortAdminType.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortAdminType.setDescription("The administratively desired type of this port. Each port will typically only be able to support a subset of these types.")
_CfcmPortOperType_Type = CfcmFcPortType
_CfcmPortOperType_Object = MibTableColumn
cfcmPortOperType = _CfcmPortOperType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 3, 1, 5),
    _CfcmPortOperType_Type()
)
cfcmPortOperType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortOperType.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortOperType.setDescription("The current operational type of this port.")
_CfcmPortFcCapClass_Type = CfcmFcClasses
_CfcmPortFcCapClass_Object = MibTableColumn
cfcmPortFcCapClass = _CfcmPortFcCapClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 3, 1, 6),
    _CfcmPortFcCapClass_Type()
)
cfcmPortFcCapClass.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortFcCapClass.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortFcCapClass.setDescription("The classes of service capability of this port.")
_CfcmPortFcOperClass_Type = CfcmFcClasses
_CfcmPortFcOperClass_Object = MibTableColumn
cfcmPortFcOperClass = _CfcmPortFcOperClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 3, 1, 7),
    _CfcmPortFcOperClass_Type()
)
cfcmPortFcOperClass.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortFcOperClass.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortFcOperClass.setDescription("The classes of service that are currently operational on this port. For an FL_Port, this is the union of the classes being supported across all attached NL_Ports.")


class _CfcmPortTransmitterType_Type(Integer32):
    """Custom type cfcmPortTransmitterType based on Integer32"""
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


_CfcmPortTransmitterType_Type.__name__ = "Integer32"
_CfcmPortTransmitterType_Object = MibTableColumn
cfcmPortTransmitterType = _CfcmPortTransmitterType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 3, 1, 8),
    _CfcmPortTransmitterType_Type()
)
cfcmPortTransmitterType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortTransmitterType.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortTransmitterType.setReference("FC-GS-3 Rev 7.01, 28 Nov 2000, sect 6.1.2.2.3")
if mibBuilder.loadTexts:
    cfcmPortTransmitterType.setDescription("The technology of the port transceiver.")


class _CfcmPortConnectorType_Type(Integer32):
    """Custom type cfcmPortConnectorType based on Integer32"""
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


_CfcmPortConnectorType_Type.__name__ = "Integer32"
_CfcmPortConnectorType_Object = MibTableColumn
cfcmPortConnectorType = _CfcmPortConnectorType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 3, 1, 9),
    _CfcmPortConnectorType_Type()
)
cfcmPortConnectorType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortConnectorType.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortConnectorType.setReference("FC-GS-3 Rev 7.01, 28 Nov 2000, sect 6.1.2.2.4")
if mibBuilder.loadTexts:
    cfcmPortConnectorType.setDescription("The module type of the port connector. This object refers to the hardware implementation of the port. It will be 'embedded' if the hardware equivalent to Gigabit interface card (GBIC) is part of the line card and is unremovable. It will be 'glm' if it's a gigabit link module (GLM). It will be 'gbicSerialId' if the GBIC serial id can be read, else it will be 'gbicNoSerialId'. It will be 'sfpSerialId', if the small form factor (SFP) pluggable GBICs serial id can be read, else it will be 'sfpNoSerialId'.")
_CfcmPortSerialNumber_Type = SnmpAdminString
_CfcmPortSerialNumber_Object = MibTableColumn
cfcmPortSerialNumber = _CfcmPortSerialNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 3, 1, 10),
    _CfcmPortSerialNumber_Type()
)
cfcmPortSerialNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortSerialNumber.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortSerialNumber.setReference("FC-GS-3 Rev 7.01, 28 Nov 2000, sect 6.1.2.2.4")
if mibBuilder.loadTexts:
    cfcmPortSerialNumber.setDescription("The serial number associated with the port (e.g., for a GBIC). If not applicable, the object's value is a zero- length string.")
_CfcmPortPhysicalNumber_Type = Unsigned32
_CfcmPortPhysicalNumber_Object = MibTableColumn
cfcmPortPhysicalNumber = _CfcmPortPhysicalNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 3, 1, 11),
    _CfcmPortPhysicalNumber_Type()
)
cfcmPortPhysicalNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortPhysicalNumber.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortPhysicalNumber.setReference("FC-GS-3 Rev 7.01, 28 Nov 2000, sect 6.1.2.2.5")
if mibBuilder.loadTexts:
    cfcmPortPhysicalNumber.setDescription("This is the port's 'Physical Port Number' as defined by GS-3.")


class _CfcmPortAdminSpeed_Type(Integer32):
    """Custom type cfcmPortAdminSpeed based on Integer32"""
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


_CfcmPortAdminSpeed_Type.__name__ = "Integer32"
_CfcmPortAdminSpeed_Object = MibTableColumn
cfcmPortAdminSpeed = _CfcmPortAdminSpeed_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 3, 1, 12),
    _CfcmPortAdminSpeed_Type()
)
cfcmPortAdminSpeed.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfcmPortAdminSpeed.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortAdminSpeed.setDescription("The speed of the interface: 'auto' - auto-negotiation 'tenGbs' - 10Gbs 'fourGbs' - 4Gbs 'twoGbs' - 2Gbs 'oneGbs' - 1Gbs 'halfGbs' - 500Mbs 'quarterGbs' - 250Mbs 'eighthGbs' - 125Mbs")


class _CfcmPortCapProtocols_Type(Bits):
    """Custom type cfcmPortCapProtocols based on Bits"""
    namedValues = NamedValues(
        *(("unknown", 0),
          ("loop", 1),
          ("fabric", 2),
          ("scsi", 3),
          ("tcpIp", 4),
          ("vi", 5),
          ("ficon", 6))
    )

_CfcmPortCapProtocols_Type.__name__ = "Bits"
_CfcmPortCapProtocols_Object = MibTableColumn
cfcmPortCapProtocols = _CfcmPortCapProtocols_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 3, 1, 13),
    _CfcmPortCapProtocols_Type()
)
cfcmPortCapProtocols.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortCapProtocols.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortCapProtocols.setDescription("A bit mask specifying the higher level protocols which are supported on this port. Note that for generic Fx_Ports, E_Ports and B_Ports, this object will indicate all protocols.")


class _CfcmPortOperProtocols_Type(Bits):
    """Custom type cfcmPortOperProtocols based on Bits"""
    namedValues = NamedValues(
        *(("unknown", 0),
          ("loop", 1),
          ("fabric", 2),
          ("scsi", 3),
          ("tcpIp", 4),
          ("vi", 5),
          ("ficon", 6))
    )

_CfcmPortOperProtocols_Type.__name__ = "Bits"
_CfcmPortOperProtocols_Object = MibTableColumn
cfcmPortOperProtocols = _CfcmPortOperProtocols_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 3, 1, 14),
    _CfcmPortOperProtocols_Type()
)
cfcmPortOperProtocols.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortOperProtocols.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortOperProtocols.setDescription("A bit mask specifying the higher level protocols which are currently operational on this port. For Fx_Ports, E_Ports and B_Ports, this object will typically have the value 'unknown'.")
_CfcmPortStatsTable_Object = MibTable
cfcmPortStatsTable = _CfcmPortStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4)
)
if mibBuilder.loadTexts:
    cfcmPortStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortStatsTable.setDescription("A list of statistics for Fibre Channel ports.")
_CfcmPortStatsEntry_Object = MibTableRow
cfcmPortStatsEntry = _CfcmPortStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cfcmPortStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortStatsEntry.setDescription("An entry containing statistics for a Fibre Channel port.")
_CfcmPortBBCreditZeros_Type = Counter64
_CfcmPortBBCreditZeros_Object = MibTableColumn
cfcmPortBBCreditZeros = _CfcmPortBBCreditZeros_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 1),
    _CfcmPortBBCreditZeros_Type()
)
cfcmPortBBCreditZeros.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortBBCreditZeros.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortBBCreditZeros.setDescription("The number of transitions in/out of the buffer-to-buffer credit zero state. The other side is not providing any credit.")
_CfcmPortFullInputBuffers_Type = Counter64
_CfcmPortFullInputBuffers_Object = MibTableColumn
cfcmPortFullInputBuffers = _CfcmPortFullInputBuffers_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 2),
    _CfcmPortFullInputBuffers_Type()
)
cfcmPortFullInputBuffers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortFullInputBuffers.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortFullInputBuffers.setDescription("The number of occurrences when all input buffers of a port were full and outbound buffer-to-buffer credit transitioned to zero, i.e., there became no credit to provide to other side.")
_CfcmPortClass2RxFrames_Type = Counter64
_CfcmPortClass2RxFrames_Object = MibTableColumn
cfcmPortClass2RxFrames = _CfcmPortClass2RxFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 3),
    _CfcmPortClass2RxFrames_Type()
)
cfcmPortClass2RxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClass2RxFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClass2RxFrames.setDescription("The number of Class 2 frames received at this port.")
_CfcmPortClass2RxOctets_Type = Counter64
_CfcmPortClass2RxOctets_Object = MibTableColumn
cfcmPortClass2RxOctets = _CfcmPortClass2RxOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 4),
    _CfcmPortClass2RxOctets_Type()
)
cfcmPortClass2RxOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClass2RxOctets.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClass2RxOctets.setDescription("The number of octets contained in Class 2 frames received at this port.")
_CfcmPortClass2TxFrames_Type = Counter64
_CfcmPortClass2TxFrames_Object = MibTableColumn
cfcmPortClass2TxFrames = _CfcmPortClass2TxFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 5),
    _CfcmPortClass2TxFrames_Type()
)
cfcmPortClass2TxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClass2TxFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClass2TxFrames.setDescription("The number of Class 2 frames transmitted out of this port.")
_CfcmPortClass2TxOctets_Type = Counter64
_CfcmPortClass2TxOctets_Object = MibTableColumn
cfcmPortClass2TxOctets = _CfcmPortClass2TxOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 6),
    _CfcmPortClass2TxOctets_Type()
)
cfcmPortClass2TxOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClass2TxOctets.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClass2TxOctets.setDescription("The number of octets contained in Class 2 frames transmitted out of this port.")
_CfcmPortClass2Discards_Type = Counter64
_CfcmPortClass2Discards_Object = MibTableColumn
cfcmPortClass2Discards = _CfcmPortClass2Discards_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 7),
    _CfcmPortClass2Discards_Type()
)
cfcmPortClass2Discards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClass2Discards.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClass2Discards.setDescription("The number of Class 2 frames that were discarded upon reception at this port.")
_CfcmPortClass2RxFbsyFrames_Type = Counter64
_CfcmPortClass2RxFbsyFrames_Object = MibTableColumn
cfcmPortClass2RxFbsyFrames = _CfcmPortClass2RxFbsyFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 8),
    _CfcmPortClass2RxFbsyFrames_Type()
)
cfcmPortClass2RxFbsyFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClass2RxFbsyFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClass2RxFbsyFrames.setDescription("The number of times that F_BSY was returned to this port as a result of a Class 2 frame that could not be delivered to the other end of the link. This can occur when either the fabric or the destination port is temporarily busy. Note that this counter will never increment for an F_Port.")
_CfcmPortClass2RxPbsyFrames_Type = Counter64
_CfcmPortClass2RxPbsyFrames_Object = MibTableColumn
cfcmPortClass2RxPbsyFrames = _CfcmPortClass2RxPbsyFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 9),
    _CfcmPortClass2RxPbsyFrames_Type()
)
cfcmPortClass2RxPbsyFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClass2RxPbsyFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClass2RxPbsyFrames.setDescription("The number of times that P_BSY was returned to this port as a result of a Class 2 frame that could not be delivered to the other end of the link. This can occur when the destination port is temporarily busy.")
_CfcmPortClass2RxFrjtFrames_Type = Counter64
_CfcmPortClass2RxFrjtFrames_Object = MibTableColumn
cfcmPortClass2RxFrjtFrames = _CfcmPortClass2RxFrjtFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 10),
    _CfcmPortClass2RxFrjtFrames_Type()
)
cfcmPortClass2RxFrjtFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClass2RxFrjtFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClass2RxFrjtFrames.setDescription("The number of times that F_RJT was returned to this port as a result of a Class 2 frame that was rejected by the fabric. Note that this counter will never increment for an F_Port.")
_CfcmPortClass2RxPrjtFrames_Type = Counter64
_CfcmPortClass2RxPrjtFrames_Object = MibTableColumn
cfcmPortClass2RxPrjtFrames = _CfcmPortClass2RxPrjtFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 11),
    _CfcmPortClass2RxPrjtFrames_Type()
)
cfcmPortClass2RxPrjtFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClass2RxPrjtFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClass2RxPrjtFrames.setDescription("The number of times that P_RJT was returned to this port as a result of a Class 2 frame that was rejected at the destination N_Port.")
_CfcmPortClass2TxFbsyFrames_Type = Counter64
_CfcmPortClass2TxFbsyFrames_Object = MibTableColumn
cfcmPortClass2TxFbsyFrames = _CfcmPortClass2TxFbsyFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 12),
    _CfcmPortClass2TxFbsyFrames_Type()
)
cfcmPortClass2TxFbsyFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClass2TxFbsyFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClass2TxFbsyFrames.setDescription("The number of times that F_BSY was generated by this port as a result of a Class 2 frame that could not be delivered because either the Fabric or the destination port was temporarily busy. Note that this counter will never increment for an N_Port.")
_CfcmPortClass2TxPbsyFrames_Type = Counter64
_CfcmPortClass2TxPbsyFrames_Object = MibTableColumn
cfcmPortClass2TxPbsyFrames = _CfcmPortClass2TxPbsyFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 13),
    _CfcmPortClass2TxPbsyFrames_Type()
)
cfcmPortClass2TxPbsyFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClass2TxPbsyFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClass2TxPbsyFrames.setDescription("The number of times that P_BSY was generated by this port as a result of a Class 2 frame that could not be delivered because the destination port was temporarily busy. Note that this counter will never increment for an F_Port.")
_CfcmPortClass2TxFrjtFrames_Type = Counter64
_CfcmPortClass2TxFrjtFrames_Object = MibTableColumn
cfcmPortClass2TxFrjtFrames = _CfcmPortClass2TxFrjtFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 14),
    _CfcmPortClass2TxFrjtFrames_Type()
)
cfcmPortClass2TxFrjtFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClass2TxFrjtFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClass2TxFrjtFrames.setDescription("The number of times that F_RJT was generated by this port as a result of a Class 2 frame being rejected by the fabric. Note that this counter will never increment for an N_Port.")
_CfcmPortClass2TxPrjtFrames_Type = Counter64
_CfcmPortClass2TxPrjtFrames_Object = MibTableColumn
cfcmPortClass2TxPrjtFrames = _CfcmPortClass2TxPrjtFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 15),
    _CfcmPortClass2TxPrjtFrames_Type()
)
cfcmPortClass2TxPrjtFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClass2TxPrjtFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClass2TxPrjtFrames.setDescription("The number of times that P_RJT was generated by this port as a result of a Class 2 frame being rejected at the destination N_Port. Note that this counter will never increment for an F_Port.")
_CfcmPortClass3RxFrames_Type = Counter64
_CfcmPortClass3RxFrames_Object = MibTableColumn
cfcmPortClass3RxFrames = _CfcmPortClass3RxFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 16),
    _CfcmPortClass3RxFrames_Type()
)
cfcmPortClass3RxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClass3RxFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClass3RxFrames.setDescription("The number of Class 3 frames received at this port.")
_CfcmPortClass3RxOctets_Type = Counter64
_CfcmPortClass3RxOctets_Object = MibTableColumn
cfcmPortClass3RxOctets = _CfcmPortClass3RxOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 17),
    _CfcmPortClass3RxOctets_Type()
)
cfcmPortClass3RxOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClass3RxOctets.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClass3RxOctets.setDescription("The number of octets contained in Class 3 frames received at this port.")
_CfcmPortClass3TxFrames_Type = Counter64
_CfcmPortClass3TxFrames_Object = MibTableColumn
cfcmPortClass3TxFrames = _CfcmPortClass3TxFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 18),
    _CfcmPortClass3TxFrames_Type()
)
cfcmPortClass3TxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClass3TxFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClass3TxFrames.setDescription("The number of Class 3 frames transmitted out of this port.")
_CfcmPortClass3TxOctets_Type = Counter64
_CfcmPortClass3TxOctets_Object = MibTableColumn
cfcmPortClass3TxOctets = _CfcmPortClass3TxOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 19),
    _CfcmPortClass3TxOctets_Type()
)
cfcmPortClass3TxOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClass3TxOctets.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClass3TxOctets.setDescription("The number of octets contained in Class 3 frames transmitted out of this port.")
_CfcmPortClass3Discards_Type = Counter64
_CfcmPortClass3Discards_Object = MibTableColumn
cfcmPortClass3Discards = _CfcmPortClass3Discards_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 20),
    _CfcmPortClass3Discards_Type()
)
cfcmPortClass3Discards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClass3Discards.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClass3Discards.setDescription("The number of Class 3 frames that were discarded upon reception at this port.")
_CfcmPortClassFRxFrames_Type = Counter32
_CfcmPortClassFRxFrames_Object = MibTableColumn
cfcmPortClassFRxFrames = _CfcmPortClassFRxFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 21),
    _CfcmPortClassFRxFrames_Type()
)
cfcmPortClassFRxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClassFRxFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClassFRxFrames.setDescription("The number of Class F frames received at this port.")
_CfcmPortClassFRxOctets_Type = Counter32
_CfcmPortClassFRxOctets_Object = MibTableColumn
cfcmPortClassFRxOctets = _CfcmPortClassFRxOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 22),
    _CfcmPortClassFRxOctets_Type()
)
cfcmPortClassFRxOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClassFRxOctets.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClassFRxOctets.setDescription("The number of octets contained in Class F frames received at this port.")
_CfcmPortClassFTxFrames_Type = Counter32
_CfcmPortClassFTxFrames_Object = MibTableColumn
cfcmPortClassFTxFrames = _CfcmPortClassFTxFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 23),
    _CfcmPortClassFTxFrames_Type()
)
cfcmPortClassFTxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClassFTxFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClassFTxFrames.setDescription("The number of Class F frames transmitted out of this port.")
_CfcmPortClassFTxOctets_Type = Counter32
_CfcmPortClassFTxOctets_Object = MibTableColumn
cfcmPortClassFTxOctets = _CfcmPortClassFTxOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 24),
    _CfcmPortClassFTxOctets_Type()
)
cfcmPortClassFTxOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClassFTxOctets.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClassFTxOctets.setDescription("The number of octets contained in Class F frames transmitted out of this port.")
_CfcmPortClassFDiscards_Type = Counter32
_CfcmPortClassFDiscards_Object = MibTableColumn
cfcmPortClassFDiscards = _CfcmPortClassFDiscards_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 4, 1, 25),
    _CfcmPortClassFDiscards_Type()
)
cfcmPortClassFDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortClassFDiscards.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClassFDiscards.setDescription("The number of Class F frames that were discarded upon reception at this port.")
_CfcmPortLcStatsTable_Object = MibTable
cfcmPortLcStatsTable = _CfcmPortLcStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 5)
)
if mibBuilder.loadTexts:
    cfcmPortLcStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcStatsTable.setDescription("A list of Counter32-based statistics which are a shadow of the Counter64 statistics in the cfcmPortStatsTable, for systems which do not support Counter64.")
_CfcmPortLcStatsEntry_Object = MibTableRow
cfcmPortLcStatsEntry = _CfcmPortLcStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cfcmPortLcStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcStatsEntry.setDescription("An entry containing low-capacity (i.e., based on Counter32) statistics for a Fibre Channel port.")
_CfcmPortLcBBCreditZeros_Type = Counter32
_CfcmPortLcBBCreditZeros_Object = MibTableColumn
cfcmPortLcBBCreditZeros = _CfcmPortLcBBCreditZeros_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 5, 1, 1),
    _CfcmPortLcBBCreditZeros_Type()
)
cfcmPortLcBBCreditZeros.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLcBBCreditZeros.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcBBCreditZeros.setDescription("The number of transitions in/out of the buffer-to-buffer credit zero state. The other side is not providing any credit.")
_CfcmPortLcFullInputBuffers_Type = Counter32
_CfcmPortLcFullInputBuffers_Object = MibTableColumn
cfcmPortLcFullInputBuffers = _CfcmPortLcFullInputBuffers_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 5, 1, 2),
    _CfcmPortLcFullInputBuffers_Type()
)
cfcmPortLcFullInputBuffers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLcFullInputBuffers.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcFullInputBuffers.setDescription("The number of occurrences when all input buffers of a port were full and outbound buffer-to-buffer credit transitioned to zero, i.e., there became no credit to provide to other side.")
_CfcmPortLcClass2RxFrames_Type = Counter32
_CfcmPortLcClass2RxFrames_Object = MibTableColumn
cfcmPortLcClass2RxFrames = _CfcmPortLcClass2RxFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 5, 1, 3),
    _CfcmPortLcClass2RxFrames_Type()
)
cfcmPortLcClass2RxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLcClass2RxFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcClass2RxFrames.setDescription("The number of Class 2 frames received at this port.")
_CfcmPortLcClass2RxOctets_Type = Counter32
_CfcmPortLcClass2RxOctets_Object = MibTableColumn
cfcmPortLcClass2RxOctets = _CfcmPortLcClass2RxOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 5, 1, 4),
    _CfcmPortLcClass2RxOctets_Type()
)
cfcmPortLcClass2RxOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLcClass2RxOctets.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcClass2RxOctets.setDescription("The number of octets contained in Class 2 frames received at this port.")
_CfcmPortLcClass2TxFrames_Type = Counter32
_CfcmPortLcClass2TxFrames_Object = MibTableColumn
cfcmPortLcClass2TxFrames = _CfcmPortLcClass2TxFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 5, 1, 5),
    _CfcmPortLcClass2TxFrames_Type()
)
cfcmPortLcClass2TxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLcClass2TxFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcClass2TxFrames.setDescription("The number of Class 2 frames transmitted out of this port.")
_CfcmPortLcClass2TxOctets_Type = Counter32
_CfcmPortLcClass2TxOctets_Object = MibTableColumn
cfcmPortLcClass2TxOctets = _CfcmPortLcClass2TxOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 5, 1, 6),
    _CfcmPortLcClass2TxOctets_Type()
)
cfcmPortLcClass2TxOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLcClass2TxOctets.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcClass2TxOctets.setDescription("The number of octets contained in Class 2 frames transmitted out of this port.")
_CfcmPortLcClass2Discards_Type = Counter32
_CfcmPortLcClass2Discards_Object = MibTableColumn
cfcmPortLcClass2Discards = _CfcmPortLcClass2Discards_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 5, 1, 7),
    _CfcmPortLcClass2Discards_Type()
)
cfcmPortLcClass2Discards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLcClass2Discards.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcClass2Discards.setDescription("The number of Class 2 frames that were discarded upon reception at this port.")
_CfcmPortLcClass2RxFbsyFrames_Type = Counter32
_CfcmPortLcClass2RxFbsyFrames_Object = MibTableColumn
cfcmPortLcClass2RxFbsyFrames = _CfcmPortLcClass2RxFbsyFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 5, 1, 8),
    _CfcmPortLcClass2RxFbsyFrames_Type()
)
cfcmPortLcClass2RxFbsyFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLcClass2RxFbsyFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcClass2RxFbsyFrames.setDescription("The number of times that F_BSY was returned to this port as a result of a Class 2 frame that could not be delivered to the other end of the link. This can occur when either the fabric or the destination port is temporarily busy. Note that this counter will never increment for an F_Port.")
_CfcmPortLcClass2RxPbsyFrames_Type = Counter32
_CfcmPortLcClass2RxPbsyFrames_Object = MibTableColumn
cfcmPortLcClass2RxPbsyFrames = _CfcmPortLcClass2RxPbsyFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 5, 1, 9),
    _CfcmPortLcClass2RxPbsyFrames_Type()
)
cfcmPortLcClass2RxPbsyFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLcClass2RxPbsyFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcClass2RxPbsyFrames.setDescription("The number of times that P_BSY was returned to this port as a result of a Class 2 frame that could not be delivered to the other end of the link. This can occur when the destination port is temporarily busy.")
_CfcmPortLcClass2RxFrjtFrames_Type = Counter32
_CfcmPortLcClass2RxFrjtFrames_Object = MibTableColumn
cfcmPortLcClass2RxFrjtFrames = _CfcmPortLcClass2RxFrjtFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 5, 1, 10),
    _CfcmPortLcClass2RxFrjtFrames_Type()
)
cfcmPortLcClass2RxFrjtFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLcClass2RxFrjtFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcClass2RxFrjtFrames.setDescription("The number of times that F_RJT was returned to this port as a result of a Class 2 frame that was rejected by the fabric. Note that this counter will never increment for an F_Port.")
_CfcmPortLcClass2RxPrjtFrames_Type = Counter32
_CfcmPortLcClass2RxPrjtFrames_Object = MibTableColumn
cfcmPortLcClass2RxPrjtFrames = _CfcmPortLcClass2RxPrjtFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 5, 1, 11),
    _CfcmPortLcClass2RxPrjtFrames_Type()
)
cfcmPortLcClass2RxPrjtFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLcClass2RxPrjtFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcClass2RxPrjtFrames.setDescription("The number of times that P_RJT was returned to this port as a result of a Class 2 frame that was rejected at the destination N_Port.")
_CfcmPortLcClass2TxFbsyFrames_Type = Counter32
_CfcmPortLcClass2TxFbsyFrames_Object = MibTableColumn
cfcmPortLcClass2TxFbsyFrames = _CfcmPortLcClass2TxFbsyFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 5, 1, 12),
    _CfcmPortLcClass2TxFbsyFrames_Type()
)
cfcmPortLcClass2TxFbsyFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLcClass2TxFbsyFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcClass2TxFbsyFrames.setDescription("The number of times that F_BSY was generated by this port as a result of a Class 2 frame that could not be delivered because either the Fabric or the destination port was temporarily busy. Note that this counter will never increment for an N_Port.")
_CfcmPortLcClass2TxPbsyFrames_Type = Counter32
_CfcmPortLcClass2TxPbsyFrames_Object = MibTableColumn
cfcmPortLcClass2TxPbsyFrames = _CfcmPortLcClass2TxPbsyFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 5, 1, 13),
    _CfcmPortLcClass2TxPbsyFrames_Type()
)
cfcmPortLcClass2TxPbsyFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLcClass2TxPbsyFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcClass2TxPbsyFrames.setDescription("The number of times that P_BSY was generated by this port as a result of a Class 2 frame that could not be delivered because the destination port was temporarily busy. Note that this counter will never increment for an F_Port.")
_CfcmPortLcClass2TxFrjtFrames_Type = Counter32
_CfcmPortLcClass2TxFrjtFrames_Object = MibTableColumn
cfcmPortLcClass2TxFrjtFrames = _CfcmPortLcClass2TxFrjtFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 5, 1, 14),
    _CfcmPortLcClass2TxFrjtFrames_Type()
)
cfcmPortLcClass2TxFrjtFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLcClass2TxFrjtFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcClass2TxFrjtFrames.setDescription("The number of times that F_RJT was generated by this port as a result of a Class 2 frame being rejected by the fabric. Note that this counter will never increment for an N_Port.")
_CfcmPortLcClass2TxPrjtFrames_Type = Counter32
_CfcmPortLcClass2TxPrjtFrames_Object = MibTableColumn
cfcmPortLcClass2TxPrjtFrames = _CfcmPortLcClass2TxPrjtFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 5, 1, 15),
    _CfcmPortLcClass2TxPrjtFrames_Type()
)
cfcmPortLcClass2TxPrjtFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLcClass2TxPrjtFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcClass2TxPrjtFrames.setDescription("The number of times that P_RJT was generated by this port as a result of a Class 2 frame being rejected at the destination N_Port. Note that this counter will never increment for an F_Port.")
_CfcmPortLcClass3RxFrames_Type = Counter32
_CfcmPortLcClass3RxFrames_Object = MibTableColumn
cfcmPortLcClass3RxFrames = _CfcmPortLcClass3RxFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 5, 1, 16),
    _CfcmPortLcClass3RxFrames_Type()
)
cfcmPortLcClass3RxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLcClass3RxFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcClass3RxFrames.setDescription("The number of Class 3 frames received at this port.")
_CfcmPortLcClass3RxOctets_Type = Counter32
_CfcmPortLcClass3RxOctets_Object = MibTableColumn
cfcmPortLcClass3RxOctets = _CfcmPortLcClass3RxOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 5, 1, 17),
    _CfcmPortLcClass3RxOctets_Type()
)
cfcmPortLcClass3RxOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLcClass3RxOctets.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcClass3RxOctets.setDescription("The number of octets contained in Class 3 frames received at this port.")
_CfcmPortLcClass3TxFrames_Type = Counter32
_CfcmPortLcClass3TxFrames_Object = MibTableColumn
cfcmPortLcClass3TxFrames = _CfcmPortLcClass3TxFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 5, 1, 18),
    _CfcmPortLcClass3TxFrames_Type()
)
cfcmPortLcClass3TxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLcClass3TxFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcClass3TxFrames.setDescription("The number of Class 3 frames transmitted out of this port.")
_CfcmPortLcClass3TxOctets_Type = Counter32
_CfcmPortLcClass3TxOctets_Object = MibTableColumn
cfcmPortLcClass3TxOctets = _CfcmPortLcClass3TxOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 5, 1, 19),
    _CfcmPortLcClass3TxOctets_Type()
)
cfcmPortLcClass3TxOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLcClass3TxOctets.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcClass3TxOctets.setDescription("The number of octets contained in Class 3 frames transmitted out of this port.")
_CfcmPortLcClass3Discards_Type = Counter32
_CfcmPortLcClass3Discards_Object = MibTableColumn
cfcmPortLcClass3Discards = _CfcmPortLcClass3Discards_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 5, 1, 20),
    _CfcmPortLcClass3Discards_Type()
)
cfcmPortLcClass3Discards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLcClass3Discards.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcClass3Discards.setDescription("The number of Class 3 frames that were discarded upon reception at this port.")
_CfcmPortErrorsTable_Object = MibTable
cfcmPortErrorsTable = _CfcmPortErrorsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 6)
)
if mibBuilder.loadTexts:
    cfcmPortErrorsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortErrorsTable.setDescription("Error counters for Fibre Channel ports.")
_CfcmPortErrorsEntry_Object = MibTableRow
cfcmPortErrorsEntry = _CfcmPortErrorsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cfcmPortErrorsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortErrorsEntry.setDescription("Error counters for a Fibre Channel port.")
_CfcmPortRxLinkResets_Type = Counter32
_CfcmPortRxLinkResets_Object = MibTableColumn
cfcmPortRxLinkResets = _CfcmPortRxLinkResets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 6, 1, 1),
    _CfcmPortRxLinkResets_Type()
)
cfcmPortRxLinkResets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortRxLinkResets.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortRxLinkResets.setDescription("The number of Link resets (LR primitives) received.")
_CfcmPortTxLinkResets_Type = Counter32
_CfcmPortTxLinkResets_Object = MibTableColumn
cfcmPortTxLinkResets = _CfcmPortTxLinkResets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 6, 1, 2),
    _CfcmPortTxLinkResets_Type()
)
cfcmPortTxLinkResets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortTxLinkResets.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortTxLinkResets.setDescription("The number of Link resets (LRs primitive) transmitted.")
_CfcmPortLinkResets_Type = Counter32
_CfcmPortLinkResets_Object = MibTableColumn
cfcmPortLinkResets = _CfcmPortLinkResets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 6, 1, 3),
    _CfcmPortLinkResets_Type()
)
cfcmPortLinkResets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLinkResets.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLinkResets.setDescription("The number of times the reset link protocol was initiated on this port. This includes the number of Loop Initialization Primitive (LIP) events on an arbitrated loop port.")
_CfcmPortRxOfflineSequences_Type = Counter32
_CfcmPortRxOfflineSequences_Object = MibTableColumn
cfcmPortRxOfflineSequences = _CfcmPortRxOfflineSequences_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 6, 1, 4),
    _CfcmPortRxOfflineSequences_Type()
)
cfcmPortRxOfflineSequences.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortRxOfflineSequences.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortRxOfflineSequences.setDescription("The number of Offline Primitive OLS received at this port.")
_CfcmPortTxOfflineSequences_Type = Counter32
_CfcmPortTxOfflineSequences_Object = MibTableColumn
cfcmPortTxOfflineSequences = _CfcmPortTxOfflineSequences_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 6, 1, 5),
    _CfcmPortTxOfflineSequences_Type()
)
cfcmPortTxOfflineSequences.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortTxOfflineSequences.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortTxOfflineSequences.setDescription("The number of Offline Primitive OLS transmitted by this port.")
_CfcmPortLinkFailures_Type = Counter32
_CfcmPortLinkFailures_Object = MibTableColumn
cfcmPortLinkFailures = _CfcmPortLinkFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 6, 1, 6),
    _CfcmPortLinkFailures_Type()
)
cfcmPortLinkFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLinkFailures.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLinkFailures.setReference("FC-PH, rev 4.3, 1 June 1994, section 29.8.")
if mibBuilder.loadTexts:
    cfcmPortLinkFailures.setDescription("The number of link failures. This count is part of FC-PH's Link Error Status Block (LESB).")
_CfcmPortLossofSynchs_Type = Counter32
_CfcmPortLossofSynchs_Object = MibTableColumn
cfcmPortLossofSynchs = _CfcmPortLossofSynchs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 6, 1, 7),
    _CfcmPortLossofSynchs_Type()
)
cfcmPortLossofSynchs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLossofSynchs.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLossofSynchs.setReference("FC-PH, rev 4.3, 1 June 1994, section 29.8.")
if mibBuilder.loadTexts:
    cfcmPortLossofSynchs.setDescription("The number of instances of synchronization loss detected at this port. This count is part of FC-PH's Link Error Status Block (LESB).")
_CfcmPortLossofSignals_Type = Counter32
_CfcmPortLossofSignals_Object = MibTableColumn
cfcmPortLossofSignals = _CfcmPortLossofSignals_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 6, 1, 8),
    _CfcmPortLossofSignals_Type()
)
cfcmPortLossofSignals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortLossofSignals.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLossofSignals.setReference("FC-PH, rev 4.3, 1 June 1994, section 29.8.")
if mibBuilder.loadTexts:
    cfcmPortLossofSignals.setDescription("The number of instances of signal loss detected at this port. This count is part of FC-PH's Link Error Status Block (LESB).")
_CfcmPortPrimSeqProtocolErrors_Type = Counter32
_CfcmPortPrimSeqProtocolErrors_Object = MibTableColumn
cfcmPortPrimSeqProtocolErrors = _CfcmPortPrimSeqProtocolErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 6, 1, 9),
    _CfcmPortPrimSeqProtocolErrors_Type()
)
cfcmPortPrimSeqProtocolErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortPrimSeqProtocolErrors.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortPrimSeqProtocolErrors.setReference("FC-PH, rev 4.3, 1 June 1994, section 29.8.")
if mibBuilder.loadTexts:
    cfcmPortPrimSeqProtocolErrors.setDescription("The number of primitive sequence protocol errors detected at this port. This count is part of CFC-PH's Link Error Status Block (LESB).")
_CfcmPortInvalidTxWords_Type = Counter32
_CfcmPortInvalidTxWords_Object = MibTableColumn
cfcmPortInvalidTxWords = _CfcmPortInvalidTxWords_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 6, 1, 10),
    _CfcmPortInvalidTxWords_Type()
)
cfcmPortInvalidTxWords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortInvalidTxWords.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortInvalidTxWords.setReference("FC-PH, rev 4.3, 1 June 1994, section 29.8.")
if mibBuilder.loadTexts:
    cfcmPortInvalidTxWords.setDescription("The number of invalid transmission words received at this port. This count is part of FC-PH's Link Error Status Block (LESB).")
_CfcmPortInvalidCRCs_Type = Counter32
_CfcmPortInvalidCRCs_Object = MibTableColumn
cfcmPortInvalidCRCs = _CfcmPortInvalidCRCs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 6, 1, 11),
    _CfcmPortInvalidCRCs_Type()
)
cfcmPortInvalidCRCs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortInvalidCRCs.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortInvalidCRCs.setReference("FC-PH, rev 4.3, 1 June 1994, section 29.8.")
if mibBuilder.loadTexts:
    cfcmPortInvalidCRCs.setDescription("The number of frames received with invalid CRC. This count is part of FC-PH's Link Error Status Block (LESB).")
_CfcmPortInvalidOrderedSets_Type = Counter32
_CfcmPortInvalidOrderedSets_Object = MibTableColumn
cfcmPortInvalidOrderedSets = _CfcmPortInvalidOrderedSets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 6, 1, 12),
    _CfcmPortInvalidOrderedSets_Type()
)
cfcmPortInvalidOrderedSets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortInvalidOrderedSets.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortInvalidOrderedSets.setDescription("The number of invalid ordered sets received at this port.")
_CfcmPortFrameTooLongs_Type = Counter32
_CfcmPortFrameTooLongs_Object = MibTableColumn
cfcmPortFrameTooLongs = _CfcmPortFrameTooLongs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 6, 1, 13),
    _CfcmPortFrameTooLongs_Type()
)
cfcmPortFrameTooLongs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortFrameTooLongs.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortFrameTooLongs.setDescription("The number of frames received at this port where the frame length was greater than what was agreed to in FLOGI/PLOGI. This could be caused by losing the end of frame delimiter.")
_CfcmPortTruncatedFrames_Type = Counter32
_CfcmPortTruncatedFrames_Object = MibTableColumn
cfcmPortTruncatedFrames = _CfcmPortTruncatedFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 6, 1, 14),
    _CfcmPortTruncatedFrames_Type()
)
cfcmPortTruncatedFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortTruncatedFrames.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortTruncatedFrames.setDescription("The number of frames received at this port where the frame length was less than the minimum indicated by the frame header - normally 24 bytes, but it could be more if the DFCTL field indicates an optional header should have been present.")
_CfcmPortAddressErrors_Type = Counter32
_CfcmPortAddressErrors_Object = MibTableColumn
cfcmPortAddressErrors = _CfcmPortAddressErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 6, 1, 15),
    _CfcmPortAddressErrors_Type()
)
cfcmPortAddressErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortAddressErrors.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortAddressErrors.setDescription("The number of frames received with unknown addressing. e.x. unknown SID or DID. the SID or DID is not known to the routing algorithm.")
_CfcmPortDelimiterErrors_Type = Counter32
_CfcmPortDelimiterErrors_Object = MibTableColumn
cfcmPortDelimiterErrors = _CfcmPortDelimiterErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 6, 1, 16),
    _CfcmPortDelimiterErrors_Type()
)
cfcmPortDelimiterErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortDelimiterErrors.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortDelimiterErrors.setDescription("The number of invalid frame delimiters received at this port. An example is a frame with a class 2 start and a class 3 at the end.")
_CfcmPortEncodingDisparityErrors_Type = Counter32
_CfcmPortEncodingDisparityErrors_Object = MibTableColumn
cfcmPortEncodingDisparityErrors = _CfcmPortEncodingDisparityErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 6, 1, 17),
    _CfcmPortEncodingDisparityErrors_Type()
)
cfcmPortEncodingDisparityErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortEncodingDisparityErrors.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortEncodingDisparityErrors.setDescription("The number of encoding disparity errors received at this port.")
_CfcmPortOtherErrors_Type = Counter32
_CfcmPortOtherErrors_Object = MibTableColumn
cfcmPortOtherErrors = _CfcmPortOtherErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 6, 1, 18),
    _CfcmPortOtherErrors_Type()
)
cfcmPortOtherErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmPortOtherErrors.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortOtherErrors.setDescription("The number of errors which were detected on this port but which were not counted by any other error counter in this row.")
_CfcmFxPortTable_Object = MibTable
cfcmFxPortTable = _CfcmFxPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 7)
)
if mibBuilder.loadTexts:
    cfcmFxPortTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFxPortTable.setDescription("Additional information about Fibre Channel ports which is specific to Fx_Ports. This table will contain one entry for each cfcmPortTable entry which represents an Fx_Port.")
_CfcmFxPortEntry_Object = MibTableRow
cfcmFxPortEntry = _CfcmFxPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 7, 1)
)
cfcmFxPortEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cfcmFxPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFxPortEntry.setDescription("Each entry contains information about FC protocol related timer values of a specific Fx_Port and information about buffer capacity, maximum data field size of frames handled by this port and other capability information.")
_CfcmFxPortRatov_Type = CfcmMilliSeconds
_CfcmFxPortRatov_Object = MibTableColumn
cfcmFxPortRatov = _CfcmFxPortRatov_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 7, 1, 1),
    _CfcmFxPortRatov_Type()
)
cfcmFxPortRatov.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmFxPortRatov.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFxPortRatov.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cfcmFxPortRatov.setDescription("The Resource_Allocation_Timeout Value configured for this Fx_Port. This is used as the timeout value for determining when to reuse an Nx_Port resource such as a Recovery_Qualifier. It represents the Error_Detect_Timeout value (see cfcmFxPortEdtov) plus twice the maximum time that a frame may be delayed within the Fabric and still be delivered.")
_CfcmFxPortEdtov_Type = CfcmMilliSeconds
_CfcmFxPortEdtov_Object = MibTableColumn
cfcmFxPortEdtov = _CfcmFxPortEdtov_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 7, 1, 2),
    _CfcmFxPortEdtov_Type()
)
cfcmFxPortEdtov.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmFxPortEdtov.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFxPortEdtov.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cfcmFxPortEdtov.setDescription("The Error_Detect_Timeout value configured for this Fx_Port. This is used as the timeout value for detecting an error condition.")
_CfcmFxPortRttov_Type = CfcmMilliSeconds
_CfcmFxPortRttov_Object = MibTableColumn
cfcmFxPortRttov = _CfcmFxPortRttov_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 7, 1, 3),
    _CfcmFxPortRttov_Type()
)
cfcmFxPortRttov.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmFxPortRttov.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFxPortRttov.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cfcmFxPortRttov.setDescription("The Receiver_Transmitter_Timeout value of this Fx_Port. This is used by the receiver logic to detect Loss of Synchronization.")
_CfcmFxPortHoldTime_Type = CfcmMicroSeconds
_CfcmFxPortHoldTime_Object = MibTableColumn
cfcmFxPortHoldTime = _CfcmFxPortHoldTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 7, 1, 4),
    _CfcmFxPortHoldTime_Type()
)
cfcmFxPortHoldTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmFxPortHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFxPortHoldTime.setUnits("microseconds")
if mibBuilder.loadTexts:
    cfcmFxPortHoldTime.setDescription("The maximum time that this Fx_Port shall hold a frame before discarding the frame if it is unable to deliver the frame. The value 0 means that this Fx_Port does not support this parameter.")
_CfcmFxPortCapBbCreditMax_Type = CfcmFcBbCredit
_CfcmFxPortCapBbCreditMax_Object = MibTableColumn
cfcmFxPortCapBbCreditMax = _CfcmFxPortCapBbCreditMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 7, 1, 5),
    _CfcmFxPortCapBbCreditMax_Type()
)
cfcmFxPortCapBbCreditMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmFxPortCapBbCreditMax.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFxPortCapBbCreditMax.setUnits("buffers")
if mibBuilder.loadTexts:
    cfcmFxPortCapBbCreditMax.setDescription("The maximum number of receive buffers which this port is capable of making available for holding frames from attached Nx_Port(s).")
_CfcmFxPortCapBbCreditMin_Type = CfcmFcBbCredit
_CfcmFxPortCapBbCreditMin_Object = MibTableColumn
cfcmFxPortCapBbCreditMin = _CfcmFxPortCapBbCreditMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 7, 1, 6),
    _CfcmFxPortCapBbCreditMin_Type()
)
cfcmFxPortCapBbCreditMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmFxPortCapBbCreditMin.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFxPortCapBbCreditMin.setUnits("buffers")
if mibBuilder.loadTexts:
    cfcmFxPortCapBbCreditMin.setDescription("The minimum number of receive buffers which this port is capable of making available for holding frames from attached Nx_Port(s).")
_CfcmFxPortCapDataFieldSizeMax_Type = CfcmFcDataFieldSize
_CfcmFxPortCapDataFieldSizeMax_Object = MibTableColumn
cfcmFxPortCapDataFieldSizeMax = _CfcmFxPortCapDataFieldSizeMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 7, 1, 7),
    _CfcmFxPortCapDataFieldSizeMax_Type()
)
cfcmFxPortCapDataFieldSizeMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmFxPortCapDataFieldSizeMax.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFxPortCapDataFieldSizeMax.setUnits("bytes")
if mibBuilder.loadTexts:
    cfcmFxPortCapDataFieldSizeMax.setDescription("The maximum size in bytes of the Data Field in a frame that this Fx_Port is capable of receiving from an attached Nx_Port.")
_CfcmFxPortCapDataFieldSizeMin_Type = CfcmFcDataFieldSize
_CfcmFxPortCapDataFieldSizeMin_Object = MibTableColumn
cfcmFxPortCapDataFieldSizeMin = _CfcmFxPortCapDataFieldSizeMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 7, 1, 8),
    _CfcmFxPortCapDataFieldSizeMin_Type()
)
cfcmFxPortCapDataFieldSizeMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmFxPortCapDataFieldSizeMin.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFxPortCapDataFieldSizeMin.setUnits("bytes")
if mibBuilder.loadTexts:
    cfcmFxPortCapDataFieldSizeMin.setDescription("The minimum size in bytes of the Data Field in a frame that this Fx_Port is capable of receiving from an attached Nx_Port.")
_CfcmFxPortCapClass2SeqDeliv_Type = TruthValue
_CfcmFxPortCapClass2SeqDeliv_Object = MibTableColumn
cfcmFxPortCapClass2SeqDeliv = _CfcmFxPortCapClass2SeqDeliv_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 7, 1, 9),
    _CfcmFxPortCapClass2SeqDeliv_Type()
)
cfcmFxPortCapClass2SeqDeliv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmFxPortCapClass2SeqDeliv.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFxPortCapClass2SeqDeliv.setDescription("An indication of whether this Fx_Port is capable of supporting Class 2 Sequential Delivery.")
_CfcmFxPortCapClass3SeqDeliv_Type = TruthValue
_CfcmFxPortCapClass3SeqDeliv_Object = MibTableColumn
cfcmFxPortCapClass3SeqDeliv = _CfcmFxPortCapClass3SeqDeliv_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 7, 1, 10),
    _CfcmFxPortCapClass3SeqDeliv_Type()
)
cfcmFxPortCapClass3SeqDeliv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmFxPortCapClass3SeqDeliv.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFxPortCapClass3SeqDeliv.setDescription("An indication of whether this Fx_Port is capable of supporting Class 3 Sequential Delivery.")
_CfcmFxPortCapHoldTimeMax_Type = CfcmMicroSeconds
_CfcmFxPortCapHoldTimeMax_Object = MibTableColumn
cfcmFxPortCapHoldTimeMax = _CfcmFxPortCapHoldTimeMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 7, 1, 11),
    _CfcmFxPortCapHoldTimeMax_Type()
)
cfcmFxPortCapHoldTimeMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmFxPortCapHoldTimeMax.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFxPortCapHoldTimeMax.setUnits("microseconds")
if mibBuilder.loadTexts:
    cfcmFxPortCapHoldTimeMax.setDescription("The maximum holding time that this Fx_Port is capable of supporting.")
_CfcmFxPortCapHoldTimeMin_Type = CfcmMicroSeconds
_CfcmFxPortCapHoldTimeMin_Object = MibTableColumn
cfcmFxPortCapHoldTimeMin = _CfcmFxPortCapHoldTimeMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 7, 1, 12),
    _CfcmFxPortCapHoldTimeMin_Type()
)
cfcmFxPortCapHoldTimeMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmFxPortCapHoldTimeMin.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFxPortCapHoldTimeMin.setUnits("microseconds")
if mibBuilder.loadTexts:
    cfcmFxPortCapHoldTimeMin.setDescription("The minimum holding time that this Fx_Port is capable of supporting.")
_CfcmISPortTable_Object = MibTable
cfcmISPortTable = _CfcmISPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 8)
)
if mibBuilder.loadTexts:
    cfcmISPortTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcmISPortTable.setDescription("Additional information about E_Ports, B_Ports, and any other type of Fibre Channel port to which inter-switch links can be connected. This table will contain one entry for each cfcmPortTable entry which represents such a port.")
_CfcmISPortEntry_Object = MibTableRow
cfcmISPortEntry = _CfcmISPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 8, 1)
)
cfcmISPortEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cfcmISPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcmISPortEntry.setDescription("Each entry contains information about a specific port connected to an inter-switch link.")
_CfcmISPortClassFCredit_Type = CfcmFcBbCredit
_CfcmISPortClassFCredit_Object = MibTableColumn
cfcmISPortClassFCredit = _CfcmISPortClassFCredit_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 8, 1, 1),
    _CfcmISPortClassFCredit_Type()
)
cfcmISPortClassFCredit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfcmISPortClassFCredit.setStatus("current")
if mibBuilder.loadTexts:
    cfcmISPortClassFCredit.setDescription("The maximum number of Class F data frames which can be transmitted by the inter-switch port without receipt of ACK or Link_Response frames.")
_CfcmISPortClassFDataFieldSize_Type = CfcmFcDataFieldSize
_CfcmISPortClassFDataFieldSize_Object = MibTableColumn
cfcmISPortClassFDataFieldSize = _CfcmISPortClassFDataFieldSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 8, 1, 2),
    _CfcmISPortClassFDataFieldSize_Type()
)
cfcmISPortClassFDataFieldSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmISPortClassFDataFieldSize.setStatus("current")
if mibBuilder.loadTexts:
    cfcmISPortClassFDataFieldSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cfcmISPortClassFDataFieldSize.setDescription("The Receive Data Field Size which the inter-switch port has agreed to support for Class F frames to/from this port. The size specifies the largest Data Field Size for an FT_1 frame.")
_CfcmFLoginTable_Object = MibTable
cfcmFLoginTable = _CfcmFLoginTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 9)
)
if mibBuilder.loadTexts:
    cfcmFLoginTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFLoginTable.setDescription("A table that contains one entry for each Nx_Port logged- in/attached to a particular Fx_Port in the switch. Each entry contains the services parameters established during the most recent Fabric Login, explicit or implicit. Note that an Fx_Port may have one or more Nx_Ports attached to it.")
_CfcmFLoginEntry_Object = MibTableRow
cfcmFLoginEntry = _CfcmFLoginEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 9, 1)
)
cfcmFLoginEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-FC-MGMT-MIB", "cfcmFLoginNxPortIndex"),
)
if mibBuilder.loadTexts:
    cfcmFLoginEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFLoginEntry.setDescription("An entry containing service parameters established from a successful Fabric Login.")


class _CfcmFLoginNxPortIndex_Type(Unsigned32):
    """Custom type cfcmFLoginNxPortIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CfcmFLoginNxPortIndex_Type.__name__ = "Unsigned32"
_CfcmFLoginNxPortIndex_Object = MibTableColumn
cfcmFLoginNxPortIndex = _CfcmFLoginNxPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 9, 1, 1),
    _CfcmFLoginNxPortIndex_Type()
)
cfcmFLoginNxPortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfcmFLoginNxPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFLoginNxPortIndex.setDescription("An arbitrary integer which uniquely identifies an Nx_Port amongst all those attached to the Fx_Port indicated by ifIndex.")
_CfcmFLoginPortWwn_Type = CfcmFcNameIdOrZero
_CfcmFLoginPortWwn_Object = MibTableColumn
cfcmFLoginPortWwn = _CfcmFLoginPortWwn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 9, 1, 2),
    _CfcmFLoginPortWwn_Type()
)
cfcmFLoginPortWwn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmFLoginPortWwn.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFLoginPortWwn.setDescription("The port name of the attached Nx_Port, or the zero-length string if unknown.")
_CfcmFLoginNodeWwn_Type = CfcmFcNameIdOrZero
_CfcmFLoginNodeWwn_Object = MibTableColumn
cfcmFLoginNodeWwn = _CfcmFLoginNodeWwn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 9, 1, 3),
    _CfcmFLoginNodeWwn_Type()
)
cfcmFLoginNodeWwn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmFLoginNodeWwn.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFLoginNodeWwn.setDescription("The node name of the attached Nx_Port, or the zero-length string if unknown.")
_CfcmFLoginBbCreditModel_Type = CfcmFcBbCreditModel
_CfcmFLoginBbCreditModel_Object = MibTableColumn
cfcmFLoginBbCreditModel = _CfcmFLoginBbCreditModel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 9, 1, 4),
    _CfcmFLoginBbCreditModel_Type()
)
cfcmFLoginBbCreditModel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmFLoginBbCreditModel.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFLoginBbCreditModel.setDescription("The buffer-to-buffer credit model in use by the Fx_Port.")
_CfcmFLoginBbCredit_Type = CfcmFcBbCredit
_CfcmFLoginBbCredit_Object = MibTableColumn
cfcmFLoginBbCredit = _CfcmFLoginBbCredit_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 9, 1, 5),
    _CfcmFLoginBbCredit_Type()
)
cfcmFLoginBbCredit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmFLoginBbCredit.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFLoginBbCredit.setDescription("The number of buffers available for holding frames to be transmitted to the attached Nx_Port. These buffers are for buffer-to-buffer flow control in the direction from Fx_Port to Nx_Port.")
_CfcmFLoginClassesAgreed_Type = CfcmFcClasses
_CfcmFLoginClassesAgreed_Object = MibTableColumn
cfcmFLoginClassesAgreed = _CfcmFLoginClassesAgreed_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 9, 1, 6),
    _CfcmFLoginClassesAgreed_Type()
)
cfcmFLoginClassesAgreed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmFLoginClassesAgreed.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFLoginClassesAgreed.setDescription("The Classes of Service which the Fx_Port has agreed to support for this Nx_Port.")
_CfcmFLoginClass2SeqDelivAgreed_Type = TruthValue
_CfcmFLoginClass2SeqDelivAgreed_Object = MibTableColumn
cfcmFLoginClass2SeqDelivAgreed = _CfcmFLoginClass2SeqDelivAgreed_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 9, 1, 7),
    _CfcmFLoginClass2SeqDelivAgreed_Type()
)
cfcmFLoginClass2SeqDelivAgreed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmFLoginClass2SeqDelivAgreed.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFLoginClass2SeqDelivAgreed.setDescription("An indication of whether the Fx_Port has agreed to support Class 2 sequential delivery for this Nx_Port. This is only meaningful if Class 2 service has been agreed.")
_CfcmFLoginClass2DataFieldSize_Type = CfcmFcDataFieldSize
_CfcmFLoginClass2DataFieldSize_Object = MibTableColumn
cfcmFLoginClass2DataFieldSize = _CfcmFLoginClass2DataFieldSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 9, 1, 8),
    _CfcmFLoginClass2DataFieldSize_Type()
)
cfcmFLoginClass2DataFieldSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmFLoginClass2DataFieldSize.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFLoginClass2DataFieldSize.setDescription("The Receive Data Field Size which the Fx_Port has agreed to support for Class 2 frames to/from this Nx_Port. The size specifies the largest Data Field Size for an FT_1 frame. This is only meaningful if Class 2 service has been agreed.")
_CfcmFLoginClass3SeqDelivAgreed_Type = TruthValue
_CfcmFLoginClass3SeqDelivAgreed_Object = MibTableColumn
cfcmFLoginClass3SeqDelivAgreed = _CfcmFLoginClass3SeqDelivAgreed_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 9, 1, 9),
    _CfcmFLoginClass3SeqDelivAgreed_Type()
)
cfcmFLoginClass3SeqDelivAgreed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmFLoginClass3SeqDelivAgreed.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFLoginClass3SeqDelivAgreed.setDescription("An indication of whether the Fx_Port has agreed to support Class 3 sequential delivery for this Nx_Port. This is only meaningful if Class 3 service has been agreed.")
_CfcmFLoginClass3DataFieldSize_Type = CfcmFcDataFieldSize
_CfcmFLoginClass3DataFieldSize_Object = MibTableColumn
cfcmFLoginClass3DataFieldSize = _CfcmFLoginClass3DataFieldSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 9, 1, 10),
    _CfcmFLoginClass3DataFieldSize_Type()
)
cfcmFLoginClass3DataFieldSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmFLoginClass3DataFieldSize.setStatus("current")
if mibBuilder.loadTexts:
    cfcmFLoginClass3DataFieldSize.setDescription("The Receive Data Field Size which the Fx_Port has agreed to support for Class 3 frames to/from this Nx_Port. The size specifies the largest Data Field Size for an FT_1 frame. This is only meaningful if Class 3 service has been agreed.")
_CfcmLinkTable_Object = MibTable
cfcmLinkTable = _CfcmLinkTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 10)
)
if mibBuilder.loadTexts:
    cfcmLinkTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcmLinkTable.setDescription("A table containing any Fibre Channel link information which is known to local Fibre Channel managed instances. One end of such a link is typically at a local port, but the table can also contain information on links for which neither end is a local port. If one end of a link terminates locally, then that end is termed 'end1'; the other end is termed 'end2'.")
_CfcmLinkEntry_Object = MibTableRow
cfcmLinkEntry = _CfcmLinkEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 10, 1)
)
cfcmLinkEntry.setIndexNames(
    (0, "CISCO-FC-MGMT-MIB", "cfcmInstanceIndex"),
    (0, "CISCO-FC-MGMT-MIB", "cfcmLinkIndex"),
)
if mibBuilder.loadTexts:
    cfcmLinkEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcmLinkEntry.setDescription("An entry containing information which a particular Fibre Channel managed instance has about a Fibre Channel link. The two ends of the link are called 'end1' and 'end2'.")
_CfcmLinkIndex_Type = Unsigned32
_CfcmLinkIndex_Object = MibTableColumn
cfcmLinkIndex = _CfcmLinkIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 10, 1, 1),
    _CfcmLinkIndex_Type()
)
cfcmLinkIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfcmLinkIndex.setStatus("current")
if mibBuilder.loadTexts:
    cfcmLinkIndex.setDescription("An arbitrary integer which uniquely identifies one link within the set of links about which a particular managed instance has information.")
_CfcmLinkEnd1NodeWwn_Type = CfcmFcNameIdOrZero
_CfcmLinkEnd1NodeWwn_Object = MibTableColumn
cfcmLinkEnd1NodeWwn = _CfcmLinkEnd1NodeWwn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 10, 1, 2),
    _CfcmLinkEnd1NodeWwn_Type()
)
cfcmLinkEnd1NodeWwn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmLinkEnd1NodeWwn.setStatus("current")
if mibBuilder.loadTexts:
    cfcmLinkEnd1NodeWwn.setDescription("The node name of end1, or the zero-length string if unknown.")
_CfcmLinkEnd1PhysPortNumber_Type = Unsigned32
_CfcmLinkEnd1PhysPortNumber_Object = MibTableColumn
cfcmLinkEnd1PhysPortNumber = _CfcmLinkEnd1PhysPortNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 10, 1, 3),
    _CfcmLinkEnd1PhysPortNumber_Type()
)
cfcmLinkEnd1PhysPortNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmLinkEnd1PhysPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    cfcmLinkEnd1PhysPortNumber.setReference("FC-GS-3 Rev 7.01, 28 Nov 2000, sect 6.1.2.2.5")
if mibBuilder.loadTexts:
    cfcmLinkEnd1PhysPortNumber.setDescription("The physical port number of end1, or zero if unknown.")
_CfcmLinkEnd1PortWwn_Type = CfcmFcNameIdOrZero
_CfcmLinkEnd1PortWwn_Object = MibTableColumn
cfcmLinkEnd1PortWwn = _CfcmLinkEnd1PortWwn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 10, 1, 4),
    _CfcmLinkEnd1PortWwn_Type()
)
cfcmLinkEnd1PortWwn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmLinkEnd1PortWwn.setStatus("current")
if mibBuilder.loadTexts:
    cfcmLinkEnd1PortWwn.setDescription("The port WWN of end1, or the zero-length string if unknown. ('end1' is local if this value is equal to the value of cfcmPortWwn in one of the rows of the cfcmPortTable.)")
_CfcmLinkEnd2NodeWwn_Type = CfcmFcNameIdOrZero
_CfcmLinkEnd2NodeWwn_Object = MibTableColumn
cfcmLinkEnd2NodeWwn = _CfcmLinkEnd2NodeWwn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 10, 1, 5),
    _CfcmLinkEnd2NodeWwn_Type()
)
cfcmLinkEnd2NodeWwn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmLinkEnd2NodeWwn.setStatus("current")
if mibBuilder.loadTexts:
    cfcmLinkEnd2NodeWwn.setDescription("The node name of end2, or the zero-length string if unknown.")
_CfcmLinkEnd2PhysPortNumber_Type = Unsigned32
_CfcmLinkEnd2PhysPortNumber_Object = MibTableColumn
cfcmLinkEnd2PhysPortNumber = _CfcmLinkEnd2PhysPortNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 10, 1, 6),
    _CfcmLinkEnd2PhysPortNumber_Type()
)
cfcmLinkEnd2PhysPortNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmLinkEnd2PhysPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    cfcmLinkEnd2PhysPortNumber.setReference("FC-GS-3 Rev 7.01, 28 Nov 2000, sect 6.1.2.2.5")
if mibBuilder.loadTexts:
    cfcmLinkEnd2PhysPortNumber.setDescription("The physical port number of end2, or zero if unknown.")
_CfcmLinkEnd2PortWwn_Type = CfcmFcNameIdOrZero
_CfcmLinkEnd2PortWwn_Object = MibTableColumn
cfcmLinkEnd2PortWwn = _CfcmLinkEnd2PortWwn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 10, 1, 7),
    _CfcmLinkEnd2PortWwn_Type()
)
cfcmLinkEnd2PortWwn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmLinkEnd2PortWwn.setStatus("current")
if mibBuilder.loadTexts:
    cfcmLinkEnd2PortWwn.setDescription("The port WWN of end2, or the zero-length string if unknown.")
_CfcmLinkEnd2AgentAddress_Type = SnmpAdminString
_CfcmLinkEnd2AgentAddress_Object = MibTableColumn
cfcmLinkEnd2AgentAddress = _CfcmLinkEnd2AgentAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 10, 1, 8),
    _CfcmLinkEnd2AgentAddress_Type()
)
cfcmLinkEnd2AgentAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmLinkEnd2AgentAddress.setStatus("current")
if mibBuilder.loadTexts:
    cfcmLinkEnd2AgentAddress.setReference("FC-GS-3 Rev 7.01, 28 Nov 2000, sect 6.1.2.1.7")
if mibBuilder.loadTexts:
    cfcmLinkEnd2AgentAddress.setDescription("The address of the SNMP agent for the Fibre Channel Interconnect Element or Platform of which end2 is a part. If the address is unknown, the value of this object is the zero-length string.")
_CfcmLinkEnd2PortType_Type = CfcmFcPortType
_CfcmLinkEnd2PortType_Object = MibTableColumn
cfcmLinkEnd2PortType = _CfcmLinkEnd2PortType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 10, 1, 9),
    _CfcmLinkEnd2PortType_Type()
)
cfcmLinkEnd2PortType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmLinkEnd2PortType.setStatus("current")
if mibBuilder.loadTexts:
    cfcmLinkEnd2PortType.setReference("FC-GS-3 Rev 7.01, 28 Nov 2000, sect 6.1.2.2.2")
if mibBuilder.loadTexts:
    cfcmLinkEnd2PortType.setDescription("The port type of end2.")
_CfcmLinkEnd2UnitType_Type = CfcmFcUnitFunctions
_CfcmLinkEnd2UnitType_Object = MibTableColumn
cfcmLinkEnd2UnitType = _CfcmLinkEnd2UnitType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 10, 1, 10),
    _CfcmLinkEnd2UnitType_Type()
)
cfcmLinkEnd2UnitType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmLinkEnd2UnitType.setStatus("current")
if mibBuilder.loadTexts:
    cfcmLinkEnd2UnitType.setReference("FC-GS-3 Rev 7.01, 28 Nov 2000, sections 6.1.2.1.2 and 6.1.2.3.2")
if mibBuilder.loadTexts:
    cfcmLinkEnd2UnitType.setDescription("The type of/function(s) performed by the Fibre Channel Interconnect Element or Platform of which end2 is a part.")
_CfcmLinkEnd2FcAddressId_Type = CfcmFcAddressId
_CfcmLinkEnd2FcAddressId_Object = MibTableColumn
cfcmLinkEnd2FcAddressId = _CfcmLinkEnd2FcAddressId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 1, 10, 1, 11),
    _CfcmLinkEnd2FcAddressId_Type()
)
cfcmLinkEnd2FcAddressId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcmLinkEnd2FcAddressId.setStatus("current")
if mibBuilder.loadTexts:
    cfcmLinkEnd2FcAddressId.setDescription("The Fibre Channel Address ID of end2, or the zero-length string if unknown.")
_CfcmgmtNotifications_ObjectIdentity = ObjectIdentity
cfcmgmtNotifications = _CfcmgmtNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 2)
)
_CfcmgmtNotifPrefix_ObjectIdentity = ObjectIdentity
cfcmgmtNotifPrefix = _CfcmgmtNotifPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 2, 0)
)
_CfcmgmtConformance_ObjectIdentity = ObjectIdentity
cfcmgmtConformance = _CfcmgmtConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 3)
)
_CfcmgmtCompliances_ObjectIdentity = ObjectIdentity
cfcmgmtCompliances = _CfcmgmtCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 3, 1)
)
_CfcmgmtGroups_ObjectIdentity = ObjectIdentity
cfcmgmtGroups = _CfcmgmtGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 3, 2)
)
cfcmPortEntry.registerAugmentions(
    ("CISCO-FC-MGMT-MIB",
     "cfcmPortStatsEntry")
)
cfcmPortStatsEntry.setIndexNames(*cfcmPortEntry.getIndexNames())
cfcmPortEntry.registerAugmentions(
    ("CISCO-FC-MGMT-MIB",
     "cfcmPortLcStatsEntry")
)
cfcmPortLcStatsEntry.setIndexNames(*cfcmPortEntry.getIndexNames())
cfcmPortEntry.registerAugmentions(
    ("CISCO-FC-MGMT-MIB",
     "cfcmPortErrorsEntry")
)
cfcmPortErrorsEntry.setIndexNames(*cfcmPortEntry.getIndexNames())

# Managed Objects groups

cfcmInstanceBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 3, 2, 1)
)
cfcmInstanceBasicGroup.setObjects(
      *(("CISCO-FC-MGMT-MIB", "cfcmInstanceWwn"),
        ("CISCO-FC-MGMT-MIB", "cfcmInstanceFunctions"),
        ("CISCO-FC-MGMT-MIB", "cfcmInstancePhysicalIndex"),
        ("CISCO-FC-MGMT-MIB", "cfcmInstanceSoftwareIndex"),
        ("CISCO-FC-MGMT-MIB", "cfcmInstanceStatus"),
        ("CISCO-FC-MGMT-MIB", "cfcmInstanceTextName"),
        ("CISCO-FC-MGMT-MIB", "cfcmInstanceDescr"),
        ("CISCO-FC-MGMT-MIB", "cfcmInstanceFabricId"))
)
if mibBuilder.loadTexts:
    cfcmInstanceBasicGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfcmInstanceBasicGroup.setDescription("Basic information about Fibre Channel managed instances.")

cfcmSwitchBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 3, 2, 2)
)
cfcmSwitchBasicGroup.setObjects(
      *(("CISCO-FC-MGMT-MIB", "cfcmSwitchDomainId"),
        ("CISCO-FC-MGMT-MIB", "cfcmSwitchPrincipal"))
)
if mibBuilder.loadTexts:
    cfcmSwitchBasicGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfcmSwitchBasicGroup.setDescription("Basic information about Fibre Channel switches.")

cfcmPortBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 3, 2, 3)
)
cfcmPortBasicGroup.setObjects(
      *(("CISCO-FC-MGMT-MIB", "cfcmPortInstanceIndex"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortWwn"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortNodeWwn"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortAdminType"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortOperType"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortFcCapClass"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortFcOperClass"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortTransmitterType"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortConnectorType"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortSerialNumber"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortPhysicalNumber"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortAdminSpeed"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortCapProtocols"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortOperProtocols"))
)
if mibBuilder.loadTexts:
    cfcmPortBasicGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortBasicGroup.setDescription("Basic information about Fibre Channel ports.")

cfcmPortStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 3, 2, 4)
)
cfcmPortStatsGroup.setObjects(
      *(("CISCO-FC-MGMT-MIB", "cfcmPortBBCreditZeros"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortFullInputBuffers"))
)
if mibBuilder.loadTexts:
    cfcmPortStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortStatsGroup.setDescription("Traffic statistics, which are not specific to any one class of service, for Fibre Channel ports.")

cfcmPortClass23StatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 3, 2, 5)
)
cfcmPortClass23StatsGroup.setObjects(
      *(("CISCO-FC-MGMT-MIB", "cfcmPortClass2RxFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClass2RxOctets"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClass2TxFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClass2TxOctets"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClass2Discards"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClass2RxFbsyFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClass2RxPbsyFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClass2RxFrjtFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClass2RxPrjtFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClass2TxFbsyFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClass2TxPbsyFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClass2TxFrjtFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClass2TxPrjtFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClass3RxFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClass3RxOctets"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClass3TxFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClass3TxOctets"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClass3Discards"))
)
if mibBuilder.loadTexts:
    cfcmPortClass23StatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClass23StatsGroup.setDescription("Traffic statistics for Class 2 and Class 3 traffic on Fibre Channel ports.")

cfcmPortClassFStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 3, 2, 6)
)
cfcmPortClassFStatsGroup.setObjects(
      *(("CISCO-FC-MGMT-MIB", "cfcmPortClassFRxFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClassFRxOctets"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClassFTxFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClassFTxOctets"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClassFDiscards"))
)
if mibBuilder.loadTexts:
    cfcmPortClassFStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortClassFStatsGroup.setDescription("Traffic statistics for Class F traffic on Fibre Channel ports.")

cfcmPortLcStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 3, 2, 7)
)
cfcmPortLcStatsGroup.setObjects(
      *(("CISCO-FC-MGMT-MIB", "cfcmPortLcBBCreditZeros"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLcFullInputBuffers"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLcClass2RxFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLcClass2RxOctets"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLcClass2TxFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLcClass2TxOctets"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLcClass2Discards"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLcClass3Discards"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLcClass3RxFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLcClass3RxOctets"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLcClass3TxFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLcClass3TxOctets"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLcClass2RxFbsyFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLcClass2RxPbsyFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLcClass2RxFrjtFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLcClass2RxPrjtFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLcClass2TxFbsyFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLcClass2TxPbsyFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLcClass2TxFrjtFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLcClass2TxPrjtFrames"))
)
if mibBuilder.loadTexts:
    cfcmPortLcStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortLcStatsGroup.setDescription("Low-capacity (32-bit) statistics for Fibre Channel ports.")

cfcmPortErrorsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 3, 2, 8)
)
cfcmPortErrorsGroup.setObjects(
      *(("CISCO-FC-MGMT-MIB", "cfcmPortRxLinkResets"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortTxLinkResets"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLinkResets"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortRxOfflineSequences"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortTxOfflineSequences"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLinkFailures"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLossofSynchs"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLossofSignals"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortPrimSeqProtocolErrors"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortInvalidTxWords"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortInvalidCRCs"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortInvalidOrderedSets"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortFrameTooLongs"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortTruncatedFrames"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortAddressErrors"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortDelimiterErrors"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortEncodingDisparityErrors"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortOtherErrors"))
)
if mibBuilder.loadTexts:
    cfcmPortErrorsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfcmPortErrorsGroup.setDescription("Error statistics for Fibre Channel ports.")

cfcmSwitchPortGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 3, 2, 9)
)
cfcmSwitchPortGroup.setObjects(
      *(("CISCO-FC-MGMT-MIB", "cfcmFxPortRatov"),
        ("CISCO-FC-MGMT-MIB", "cfcmFxPortEdtov"),
        ("CISCO-FC-MGMT-MIB", "cfcmFxPortRttov"),
        ("CISCO-FC-MGMT-MIB", "cfcmFxPortHoldTime"),
        ("CISCO-FC-MGMT-MIB", "cfcmFxPortCapBbCreditMax"),
        ("CISCO-FC-MGMT-MIB", "cfcmFxPortCapBbCreditMin"),
        ("CISCO-FC-MGMT-MIB", "cfcmFxPortCapDataFieldSizeMax"),
        ("CISCO-FC-MGMT-MIB", "cfcmFxPortCapDataFieldSizeMin"),
        ("CISCO-FC-MGMT-MIB", "cfcmFxPortCapClass2SeqDeliv"),
        ("CISCO-FC-MGMT-MIB", "cfcmFxPortCapClass3SeqDeliv"),
        ("CISCO-FC-MGMT-MIB", "cfcmFxPortCapHoldTimeMax"),
        ("CISCO-FC-MGMT-MIB", "cfcmFxPortCapHoldTimeMin"),
        ("CISCO-FC-MGMT-MIB", "cfcmISPortClassFCredit"),
        ("CISCO-FC-MGMT-MIB", "cfcmISPortClassFDataFieldSize"))
)
if mibBuilder.loadTexts:
    cfcmSwitchPortGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfcmSwitchPortGroup.setDescription("Information about ports on a Fibre Channel switch.")

cfcmSwitchLoginGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 3, 2, 10)
)
cfcmSwitchLoginGroup.setObjects(
      *(("CISCO-FC-MGMT-MIB", "cfcmFLoginPortWwn"),
        ("CISCO-FC-MGMT-MIB", "cfcmFLoginNodeWwn"),
        ("CISCO-FC-MGMT-MIB", "cfcmFLoginBbCreditModel"),
        ("CISCO-FC-MGMT-MIB", "cfcmFLoginBbCredit"),
        ("CISCO-FC-MGMT-MIB", "cfcmFLoginClassesAgreed"),
        ("CISCO-FC-MGMT-MIB", "cfcmFLoginClass2SeqDelivAgreed"),
        ("CISCO-FC-MGMT-MIB", "cfcmFLoginClass2DataFieldSize"),
        ("CISCO-FC-MGMT-MIB", "cfcmFLoginClass3SeqDelivAgreed"),
        ("CISCO-FC-MGMT-MIB", "cfcmFLoginClass3DataFieldSize"))
)
if mibBuilder.loadTexts:
    cfcmSwitchLoginGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfcmSwitchLoginGroup.setDescription("Information known to a Fibre Channel switch about attached/logged-in Nx_Ports.")

cfcmLinkBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 3, 2, 11)
)
cfcmLinkBasicGroup.setObjects(
      *(("CISCO-FC-MGMT-MIB", "cfcmLinkEnd1NodeWwn"),
        ("CISCO-FC-MGMT-MIB", "cfcmLinkEnd1PhysPortNumber"),
        ("CISCO-FC-MGMT-MIB", "cfcmLinkEnd1PortWwn"),
        ("CISCO-FC-MGMT-MIB", "cfcmLinkEnd2NodeWwn"),
        ("CISCO-FC-MGMT-MIB", "cfcmLinkEnd2PhysPortNumber"),
        ("CISCO-FC-MGMT-MIB", "cfcmLinkEnd2PortWwn"),
        ("CISCO-FC-MGMT-MIB", "cfcmLinkEnd2AgentAddress"),
        ("CISCO-FC-MGMT-MIB", "cfcmLinkEnd2PortType"),
        ("CISCO-FC-MGMT-MIB", "cfcmLinkEnd2UnitType"),
        ("CISCO-FC-MGMT-MIB", "cfcmLinkEnd2FcAddressId"))
)
if mibBuilder.loadTexts:
    cfcmLinkBasicGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfcmLinkBasicGroup.setDescription("Information about Fibre Channel links.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cfcmgmtCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 999999, 3, 1, 1)
)
cfcmgmtCompliance.setObjects(
      *(("CISCO-FC-MGMT-MIB", "cfcmInstanceBasicGroup"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortBasicGroup"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortStatsGroup"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortErrorsGroup"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClass23StatsGroup"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortClassFStatsGroup"),
        ("CISCO-FC-MGMT-MIB", "cfcmPortLcStatsGroup"),
        ("CISCO-FC-MGMT-MIB", "cfcmSwitchBasicGroup"),
        ("CISCO-FC-MGMT-MIB", "cfcmSwitchPortGroup"),
        ("CISCO-FC-MGMT-MIB", "cfcmSwitchLoginGroup"))
)
if mibBuilder.loadTexts:
    cfcmgmtCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cfcmgmtCompliance.setDescription("Describes the requirements for compliance to this Fibre Channel Management MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FC-MGMT-MIB",
    **{"CfcmFcNameIdOrZero": CfcmFcNameIdOrZero,
       "CfcmFcAddressId": CfcmFcAddressId,
       "CfcmDomainIdOrZero": CfcmDomainIdOrZero,
       "CfcmFcPortType": CfcmFcPortType,
       "CfcmFcClasses": CfcmFcClasses,
       "CfcmFcBbCredit": CfcmFcBbCredit,
       "CfcmFcBbCreditModel": CfcmFcBbCreditModel,
       "CfcmFcDataFieldSize": CfcmFcDataFieldSize,
       "CfcmFcUnitFunctions": CfcmFcUnitFunctions,
       "CfcmPhysicalIndexOrZero": CfcmPhysicalIndexOrZero,
       "CfcmHrSWInstalledIndexOrZero": CfcmHrSWInstalledIndexOrZero,
       "CfcmMilliSeconds": CfcmMilliSeconds,
       "CfcmMicroSeconds": CfcmMicroSeconds,
       "ciscoFcMgmtMIB": ciscoFcMgmtMIB,
       "cfcmgmtObjects": cfcmgmtObjects,
       "cfcmInstanceTable": cfcmInstanceTable,
       "cfcmInstanceEntry": cfcmInstanceEntry,
       "cfcmInstanceIndex": cfcmInstanceIndex,
       "cfcmInstanceWwn": cfcmInstanceWwn,
       "cfcmInstanceFunctions": cfcmInstanceFunctions,
       "cfcmInstancePhysicalIndex": cfcmInstancePhysicalIndex,
       "cfcmInstanceSoftwareIndex": cfcmInstanceSoftwareIndex,
       "cfcmInstanceStatus": cfcmInstanceStatus,
       "cfcmInstanceTextName": cfcmInstanceTextName,
       "cfcmInstanceDescr": cfcmInstanceDescr,
       "cfcmInstanceFabricId": cfcmInstanceFabricId,
       "cfcmSwitchTable": cfcmSwitchTable,
       "cfcmSwitchEntry": cfcmSwitchEntry,
       "cfcmSwitchIndex": cfcmSwitchIndex,
       "cfcmSwitchDomainId": cfcmSwitchDomainId,
       "cfcmSwitchPrincipal": cfcmSwitchPrincipal,
       "cfcmPortTable": cfcmPortTable,
       "cfcmPortEntry": cfcmPortEntry,
       "cfcmPortInstanceIndex": cfcmPortInstanceIndex,
       "cfcmPortWwn": cfcmPortWwn,
       "cfcmPortNodeWwn": cfcmPortNodeWwn,
       "cfcmPortAdminType": cfcmPortAdminType,
       "cfcmPortOperType": cfcmPortOperType,
       "cfcmPortFcCapClass": cfcmPortFcCapClass,
       "cfcmPortFcOperClass": cfcmPortFcOperClass,
       "cfcmPortTransmitterType": cfcmPortTransmitterType,
       "cfcmPortConnectorType": cfcmPortConnectorType,
       "cfcmPortSerialNumber": cfcmPortSerialNumber,
       "cfcmPortPhysicalNumber": cfcmPortPhysicalNumber,
       "cfcmPortAdminSpeed": cfcmPortAdminSpeed,
       "cfcmPortCapProtocols": cfcmPortCapProtocols,
       "cfcmPortOperProtocols": cfcmPortOperProtocols,
       "cfcmPortStatsTable": cfcmPortStatsTable,
       "cfcmPortStatsEntry": cfcmPortStatsEntry,
       "cfcmPortBBCreditZeros": cfcmPortBBCreditZeros,
       "cfcmPortFullInputBuffers": cfcmPortFullInputBuffers,
       "cfcmPortClass2RxFrames": cfcmPortClass2RxFrames,
       "cfcmPortClass2RxOctets": cfcmPortClass2RxOctets,
       "cfcmPortClass2TxFrames": cfcmPortClass2TxFrames,
       "cfcmPortClass2TxOctets": cfcmPortClass2TxOctets,
       "cfcmPortClass2Discards": cfcmPortClass2Discards,
       "cfcmPortClass2RxFbsyFrames": cfcmPortClass2RxFbsyFrames,
       "cfcmPortClass2RxPbsyFrames": cfcmPortClass2RxPbsyFrames,
       "cfcmPortClass2RxFrjtFrames": cfcmPortClass2RxFrjtFrames,
       "cfcmPortClass2RxPrjtFrames": cfcmPortClass2RxPrjtFrames,
       "cfcmPortClass2TxFbsyFrames": cfcmPortClass2TxFbsyFrames,
       "cfcmPortClass2TxPbsyFrames": cfcmPortClass2TxPbsyFrames,
       "cfcmPortClass2TxFrjtFrames": cfcmPortClass2TxFrjtFrames,
       "cfcmPortClass2TxPrjtFrames": cfcmPortClass2TxPrjtFrames,
       "cfcmPortClass3RxFrames": cfcmPortClass3RxFrames,
       "cfcmPortClass3RxOctets": cfcmPortClass3RxOctets,
       "cfcmPortClass3TxFrames": cfcmPortClass3TxFrames,
       "cfcmPortClass3TxOctets": cfcmPortClass3TxOctets,
       "cfcmPortClass3Discards": cfcmPortClass3Discards,
       "cfcmPortClassFRxFrames": cfcmPortClassFRxFrames,
       "cfcmPortClassFRxOctets": cfcmPortClassFRxOctets,
       "cfcmPortClassFTxFrames": cfcmPortClassFTxFrames,
       "cfcmPortClassFTxOctets": cfcmPortClassFTxOctets,
       "cfcmPortClassFDiscards": cfcmPortClassFDiscards,
       "cfcmPortLcStatsTable": cfcmPortLcStatsTable,
       "cfcmPortLcStatsEntry": cfcmPortLcStatsEntry,
       "cfcmPortLcBBCreditZeros": cfcmPortLcBBCreditZeros,
       "cfcmPortLcFullInputBuffers": cfcmPortLcFullInputBuffers,
       "cfcmPortLcClass2RxFrames": cfcmPortLcClass2RxFrames,
       "cfcmPortLcClass2RxOctets": cfcmPortLcClass2RxOctets,
       "cfcmPortLcClass2TxFrames": cfcmPortLcClass2TxFrames,
       "cfcmPortLcClass2TxOctets": cfcmPortLcClass2TxOctets,
       "cfcmPortLcClass2Discards": cfcmPortLcClass2Discards,
       "cfcmPortLcClass2RxFbsyFrames": cfcmPortLcClass2RxFbsyFrames,
       "cfcmPortLcClass2RxPbsyFrames": cfcmPortLcClass2RxPbsyFrames,
       "cfcmPortLcClass2RxFrjtFrames": cfcmPortLcClass2RxFrjtFrames,
       "cfcmPortLcClass2RxPrjtFrames": cfcmPortLcClass2RxPrjtFrames,
       "cfcmPortLcClass2TxFbsyFrames": cfcmPortLcClass2TxFbsyFrames,
       "cfcmPortLcClass2TxPbsyFrames": cfcmPortLcClass2TxPbsyFrames,
       "cfcmPortLcClass2TxFrjtFrames": cfcmPortLcClass2TxFrjtFrames,
       "cfcmPortLcClass2TxPrjtFrames": cfcmPortLcClass2TxPrjtFrames,
       "cfcmPortLcClass3RxFrames": cfcmPortLcClass3RxFrames,
       "cfcmPortLcClass3RxOctets": cfcmPortLcClass3RxOctets,
       "cfcmPortLcClass3TxFrames": cfcmPortLcClass3TxFrames,
       "cfcmPortLcClass3TxOctets": cfcmPortLcClass3TxOctets,
       "cfcmPortLcClass3Discards": cfcmPortLcClass3Discards,
       "cfcmPortErrorsTable": cfcmPortErrorsTable,
       "cfcmPortErrorsEntry": cfcmPortErrorsEntry,
       "cfcmPortRxLinkResets": cfcmPortRxLinkResets,
       "cfcmPortTxLinkResets": cfcmPortTxLinkResets,
       "cfcmPortLinkResets": cfcmPortLinkResets,
       "cfcmPortRxOfflineSequences": cfcmPortRxOfflineSequences,
       "cfcmPortTxOfflineSequences": cfcmPortTxOfflineSequences,
       "cfcmPortLinkFailures": cfcmPortLinkFailures,
       "cfcmPortLossofSynchs": cfcmPortLossofSynchs,
       "cfcmPortLossofSignals": cfcmPortLossofSignals,
       "cfcmPortPrimSeqProtocolErrors": cfcmPortPrimSeqProtocolErrors,
       "cfcmPortInvalidTxWords": cfcmPortInvalidTxWords,
       "cfcmPortInvalidCRCs": cfcmPortInvalidCRCs,
       "cfcmPortInvalidOrderedSets": cfcmPortInvalidOrderedSets,
       "cfcmPortFrameTooLongs": cfcmPortFrameTooLongs,
       "cfcmPortTruncatedFrames": cfcmPortTruncatedFrames,
       "cfcmPortAddressErrors": cfcmPortAddressErrors,
       "cfcmPortDelimiterErrors": cfcmPortDelimiterErrors,
       "cfcmPortEncodingDisparityErrors": cfcmPortEncodingDisparityErrors,
       "cfcmPortOtherErrors": cfcmPortOtherErrors,
       "cfcmFxPortTable": cfcmFxPortTable,
       "cfcmFxPortEntry": cfcmFxPortEntry,
       "cfcmFxPortRatov": cfcmFxPortRatov,
       "cfcmFxPortEdtov": cfcmFxPortEdtov,
       "cfcmFxPortRttov": cfcmFxPortRttov,
       "cfcmFxPortHoldTime": cfcmFxPortHoldTime,
       "cfcmFxPortCapBbCreditMax": cfcmFxPortCapBbCreditMax,
       "cfcmFxPortCapBbCreditMin": cfcmFxPortCapBbCreditMin,
       "cfcmFxPortCapDataFieldSizeMax": cfcmFxPortCapDataFieldSizeMax,
       "cfcmFxPortCapDataFieldSizeMin": cfcmFxPortCapDataFieldSizeMin,
       "cfcmFxPortCapClass2SeqDeliv": cfcmFxPortCapClass2SeqDeliv,
       "cfcmFxPortCapClass3SeqDeliv": cfcmFxPortCapClass3SeqDeliv,
       "cfcmFxPortCapHoldTimeMax": cfcmFxPortCapHoldTimeMax,
       "cfcmFxPortCapHoldTimeMin": cfcmFxPortCapHoldTimeMin,
       "cfcmISPortTable": cfcmISPortTable,
       "cfcmISPortEntry": cfcmISPortEntry,
       "cfcmISPortClassFCredit": cfcmISPortClassFCredit,
       "cfcmISPortClassFDataFieldSize": cfcmISPortClassFDataFieldSize,
       "cfcmFLoginTable": cfcmFLoginTable,
       "cfcmFLoginEntry": cfcmFLoginEntry,
       "cfcmFLoginNxPortIndex": cfcmFLoginNxPortIndex,
       "cfcmFLoginPortWwn": cfcmFLoginPortWwn,
       "cfcmFLoginNodeWwn": cfcmFLoginNodeWwn,
       "cfcmFLoginBbCreditModel": cfcmFLoginBbCreditModel,
       "cfcmFLoginBbCredit": cfcmFLoginBbCredit,
       "cfcmFLoginClassesAgreed": cfcmFLoginClassesAgreed,
       "cfcmFLoginClass2SeqDelivAgreed": cfcmFLoginClass2SeqDelivAgreed,
       "cfcmFLoginClass2DataFieldSize": cfcmFLoginClass2DataFieldSize,
       "cfcmFLoginClass3SeqDelivAgreed": cfcmFLoginClass3SeqDelivAgreed,
       "cfcmFLoginClass3DataFieldSize": cfcmFLoginClass3DataFieldSize,
       "cfcmLinkTable": cfcmLinkTable,
       "cfcmLinkEntry": cfcmLinkEntry,
       "cfcmLinkIndex": cfcmLinkIndex,
       "cfcmLinkEnd1NodeWwn": cfcmLinkEnd1NodeWwn,
       "cfcmLinkEnd1PhysPortNumber": cfcmLinkEnd1PhysPortNumber,
       "cfcmLinkEnd1PortWwn": cfcmLinkEnd1PortWwn,
       "cfcmLinkEnd2NodeWwn": cfcmLinkEnd2NodeWwn,
       "cfcmLinkEnd2PhysPortNumber": cfcmLinkEnd2PhysPortNumber,
       "cfcmLinkEnd2PortWwn": cfcmLinkEnd2PortWwn,
       "cfcmLinkEnd2AgentAddress": cfcmLinkEnd2AgentAddress,
       "cfcmLinkEnd2PortType": cfcmLinkEnd2PortType,
       "cfcmLinkEnd2UnitType": cfcmLinkEnd2UnitType,
       "cfcmLinkEnd2FcAddressId": cfcmLinkEnd2FcAddressId,
       "cfcmgmtNotifications": cfcmgmtNotifications,
       "cfcmgmtNotifPrefix": cfcmgmtNotifPrefix,
       "cfcmgmtConformance": cfcmgmtConformance,
       "cfcmgmtCompliances": cfcmgmtCompliances,
       "cfcmgmtCompliance": cfcmgmtCompliance,
       "cfcmgmtGroups": cfcmgmtGroups,
       "cfcmInstanceBasicGroup": cfcmInstanceBasicGroup,
       "cfcmSwitchBasicGroup": cfcmSwitchBasicGroup,
       "cfcmPortBasicGroup": cfcmPortBasicGroup,
       "cfcmPortStatsGroup": cfcmPortStatsGroup,
       "cfcmPortClass23StatsGroup": cfcmPortClass23StatsGroup,
       "cfcmPortClassFStatsGroup": cfcmPortClassFStatsGroup,
       "cfcmPortLcStatsGroup": cfcmPortLcStatsGroup,
       "cfcmPortErrorsGroup": cfcmPortErrorsGroup,
       "cfcmSwitchPortGroup": cfcmSwitchPortGroup,
       "cfcmSwitchLoginGroup": cfcmSwitchLoginGroup,
       "cfcmLinkBasicGroup": cfcmLinkBasicGroup}
)
