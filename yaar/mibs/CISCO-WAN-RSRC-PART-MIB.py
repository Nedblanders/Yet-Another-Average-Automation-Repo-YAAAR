# SNMP MIB module (CISCO-WAN-RSRC-PART-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-RSRC-PART-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:20:27 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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

ciscoWANRsrcPartMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 125)
)
if mibBuilder.loadTexts:
    ciscoWANRsrcPartMIB.setRevisions(
        ("2002-09-14 00:00",
         "2002-03-06 00:00",
         "1999-10-12 00:00")
    )
if mibBuilder.loadTexts:
    ciscoWANRsrcPartMIB.setLastUpdated("200209140000Z")
if mibBuilder.loadTexts:
    ciscoWANRsrcPartMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWANRsrcPartMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWANRsrcPartMIB.setDescription("The MIB module to manage resource partition objects. A resource partition is configured on a virtual interface (ifType value atmVirtual(149)) or atm interface (ifType value atm(37)). An administrator can partition connection related resources like VPI, VCI ranges, bandwidth and total amount of available connection entries in the switch through these MIB tables. Terminolgies used: VSI - Virtual Switch Interface, a hardware-independent switch control protocol. This allows a Switch to be controlled by a multiple controllers such as PNNI, MPLS. These control planes can be internal or external to the switch.The VSI interface defines the messages and associated functions which allow communication between the controller and the switch.This interface is expected to support all types of connections (voice,data,frame relay,ATM) for PVCs, SPVCs and SVCs. VSI Master - software component which requests connections and receives switch generic information. This controls one or more VSI Slaves. This may run on the switch or a dedicated controller platform. This is the master module.It performs the interface to the higher layer networking software and handles all VSI related functions. Controller - Software ( and possibly hardware) which manages topology and network resources and performs VSI Master function. This performs source routing for end-to-end SVCs, including general call acceptance GCAC,setup calls with other controllers. PNNI and MPLS are examples of controllers. ILMI - Integrated Local Management Interface (ILMI). An ATM Forum defined, SNMP-based management protocol for an ATM UNI. It provides interface status and configuration information, and also supports dynamic ATM address registration. CAC - Call Admission Control (CAC). When a new call coming to the gateway, a process checks the availability of the resources involved in the connection establishment before the gateway sets up the call. ATM - Asynchronous Transfer Mode (ATM). PNNI - Private Network to Network Interface (PNNI). MPLS - MultiProtocol Label Switching (MPLS). GCAC - Generic Connection Admittance Control (GCAC). PVC - Permanent Virtual Circuits (PVC). SVC - Switched Virtual Circuits (SVC). SPVC - Soft Permanent Virtual Circuits (SPVC). VPI - Virtual Path Identifier (VPI). VCI - Virtual Circuit Identifier (VCI). ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoWANRsrcPartMIBObjects_ObjectIdentity = ObjectIdentity
ciscoWANRsrcPartMIBObjects = _CiscoWANRsrcPartMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1)
)
_CwRsrcPartConfGrp_ObjectIdentity = ObjectIdentity
cwRsrcPartConfGrp = _CwRsrcPartConfGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1)
)
_CwRsrcPartConfTable_Object = MibTable
cwRsrcPartConfTable = _CwRsrcPartConfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cwRsrcPartConfTable.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartConfTable.setDescription("This table is for configuring resource partition parameters. A resource partition is configured on an interface whose ifType is atmVirtual(149) or atm(37). An entry can be added, deleted or modified. Entries in this table can be modified through the commands provided by the CLI also.")
_CwRsrcPartConfEntry_Object = MibTableRow
cwRsrcPartConfEntry = _CwRsrcPartConfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 1, 1)
)
cwRsrcPartConfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartID"),
)
if mibBuilder.loadTexts:
    cwRsrcPartConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartConfEntry.setDescription("An entry for a resource partition. A resource partition has to be created before connections can be added to the interface. In the following objects, ingress direction means, from network to switch, and egress direction means, from switch to network.")


class _CwRsrcPartID_Type(Unsigned32):
    """Custom type cwRsrcPartID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CwRsrcPartID_Type.__name__ = "Unsigned32"
_CwRsrcPartID_Object = MibTableColumn
cwRsrcPartID = _CwRsrcPartID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 1, 1, 1),
    _CwRsrcPartID_Type()
)
cwRsrcPartID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwRsrcPartID.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartID.setDescription("This is resource partition identifier. One interface can have multiple resource partitions on it.")


class _CwRsrcPartController_Type(Unsigned32):
    """Custom type cwRsrcPartController based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CwRsrcPartController_Type.__name__ = "Unsigned32"
_CwRsrcPartController_Object = MibTableColumn
cwRsrcPartController = _CwRsrcPartController_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 1, 1, 2),
    _CwRsrcPartController_Type()
)
cwRsrcPartController.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwRsrcPartController.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartController.setDescription("This is controller identifier. Once a resource partition is added the controller identified by this identifier can access resources configured for this partition.")


class _CwRsrcPartEgrGuarPctBwConf_Type(Unsigned32):
    """Custom type cwRsrcPartEgrGuarPctBwConf based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000),
    )


_CwRsrcPartEgrGuarPctBwConf_Type.__name__ = "Unsigned32"
_CwRsrcPartEgrGuarPctBwConf_Object = MibTableColumn
cwRsrcPartEgrGuarPctBwConf = _CwRsrcPartEgrGuarPctBwConf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 1, 1, 3),
    _CwRsrcPartEgrGuarPctBwConf_Type()
)
cwRsrcPartEgrGuarPctBwConf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwRsrcPartEgrGuarPctBwConf.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartEgrGuarPctBwConf.setUnits("0.0001 percentage")
if mibBuilder.loadTexts:
    cwRsrcPartEgrGuarPctBwConf.setDescription("The guaranteed percentage bandwidth reserved for the resource partition in egress direction. The sum of all resource partition guaranteed bandwidths cannot exceed 100% of interface's guaranteed bandwidth.")


class _CwRsrcPartEgrMaxPctBwConf_Type(Unsigned32):
    """Custom type cwRsrcPartEgrMaxPctBwConf based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000),
    )


_CwRsrcPartEgrMaxPctBwConf_Type.__name__ = "Unsigned32"
_CwRsrcPartEgrMaxPctBwConf_Object = MibTableColumn
cwRsrcPartEgrMaxPctBwConf = _CwRsrcPartEgrMaxPctBwConf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 1, 1, 4),
    _CwRsrcPartEgrMaxPctBwConf_Type()
)
cwRsrcPartEgrMaxPctBwConf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwRsrcPartEgrMaxPctBwConf.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartEgrMaxPctBwConf.setUnits("0.0001 percentage")
if mibBuilder.loadTexts:
    cwRsrcPartEgrMaxPctBwConf.setDescription("The maximum percentage bandwidth for the resource partition in egress direction. This is not the guaranteed bandwidth. If bandwidth is available, the resource partition will be allocated bandwidth up to this value.")


class _CwRsrcPartIngGuarPctBwConf_Type(Unsigned32):
    """Custom type cwRsrcPartIngGuarPctBwConf based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000),
    )


_CwRsrcPartIngGuarPctBwConf_Type.__name__ = "Unsigned32"
_CwRsrcPartIngGuarPctBwConf_Object = MibTableColumn
cwRsrcPartIngGuarPctBwConf = _CwRsrcPartIngGuarPctBwConf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 1, 1, 5),
    _CwRsrcPartIngGuarPctBwConf_Type()
)
cwRsrcPartIngGuarPctBwConf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwRsrcPartIngGuarPctBwConf.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartIngGuarPctBwConf.setUnits("0.0001 percentage")
if mibBuilder.loadTexts:
    cwRsrcPartIngGuarPctBwConf.setDescription("The guaranteed percentage bandwidth reserved for the resource partition in ingress direction. The sum of all resource partition guaranteed bandwidths cannot exceed 100% of the interface's guaranteed bandwidth.")


class _CwRsrcPartIngMaxPctBwConf_Type(Unsigned32):
    """Custom type cwRsrcPartIngMaxPctBwConf based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000),
    )


_CwRsrcPartIngMaxPctBwConf_Type.__name__ = "Unsigned32"
_CwRsrcPartIngMaxPctBwConf_Object = MibTableColumn
cwRsrcPartIngMaxPctBwConf = _CwRsrcPartIngMaxPctBwConf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 1, 1, 6),
    _CwRsrcPartIngMaxPctBwConf_Type()
)
cwRsrcPartIngMaxPctBwConf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwRsrcPartIngMaxPctBwConf.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartIngMaxPctBwConf.setUnits("0.0001 percentage")
if mibBuilder.loadTexts:
    cwRsrcPartIngMaxPctBwConf.setDescription(" The maximum percentage bandwidth allocated for the resource partition in ingress direction. This is not the guaranteed bandwidth. If bandwidth is available, the resource partition will be allocated bandwidth up to this value.")


class _CwRsrcPartEgrPctBwUsed_Type(Unsigned32):
    """Custom type cwRsrcPartEgrPctBwUsed based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000),
    )


_CwRsrcPartEgrPctBwUsed_Type.__name__ = "Unsigned32"
_CwRsrcPartEgrPctBwUsed_Object = MibTableColumn
cwRsrcPartEgrPctBwUsed = _CwRsrcPartEgrPctBwUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 1, 1, 7),
    _CwRsrcPartEgrPctBwUsed_Type()
)
cwRsrcPartEgrPctBwUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwRsrcPartEgrPctBwUsed.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartEgrPctBwUsed.setUnits("0.0001 percentage")
if mibBuilder.loadTexts:
    cwRsrcPartEgrPctBwUsed.setDescription(" This is the percentage bandwidth used by the resource partition in egress direction.")


class _CwRsrcPartIngPctBwUsed_Type(Unsigned32):
    """Custom type cwRsrcPartIngPctBwUsed based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000),
    )


_CwRsrcPartIngPctBwUsed_Type.__name__ = "Unsigned32"
_CwRsrcPartIngPctBwUsed_Object = MibTableColumn
cwRsrcPartIngPctBwUsed = _CwRsrcPartIngPctBwUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 1, 1, 8),
    _CwRsrcPartIngPctBwUsed_Type()
)
cwRsrcPartIngPctBwUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwRsrcPartIngPctBwUsed.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartIngPctBwUsed.setUnits("0.0001 percentage")
if mibBuilder.loadTexts:
    cwRsrcPartIngPctBwUsed.setDescription(" This is the percentage bandwidth used by the resource partition in ingress direction.")


class _CwRsrcPartEgrPctBwAvail_Type(Unsigned32):
    """Custom type cwRsrcPartEgrPctBwAvail based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000),
    )


_CwRsrcPartEgrPctBwAvail_Type.__name__ = "Unsigned32"
_CwRsrcPartEgrPctBwAvail_Object = MibTableColumn
cwRsrcPartEgrPctBwAvail = _CwRsrcPartEgrPctBwAvail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 1, 1, 9),
    _CwRsrcPartEgrPctBwAvail_Type()
)
cwRsrcPartEgrPctBwAvail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwRsrcPartEgrPctBwAvail.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartEgrPctBwAvail.setUnits("0.0001 percentage")
if mibBuilder.loadTexts:
    cwRsrcPartEgrPctBwAvail.setDescription(" This is the percentage bandwidth available on the resource partition in egress direction.")


class _CwRsrcPartIngPctBwAvail_Type(Unsigned32):
    """Custom type cwRsrcPartIngPctBwAvail based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000),
    )


_CwRsrcPartIngPctBwAvail_Type.__name__ = "Unsigned32"
_CwRsrcPartIngPctBwAvail_Object = MibTableColumn
cwRsrcPartIngPctBwAvail = _CwRsrcPartIngPctBwAvail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 1, 1, 10),
    _CwRsrcPartIngPctBwAvail_Type()
)
cwRsrcPartIngPctBwAvail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwRsrcPartIngPctBwAvail.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartIngPctBwAvail.setUnits("0.0001 percentage")
if mibBuilder.loadTexts:
    cwRsrcPartIngPctBwAvail.setDescription(" This is the percentage bandwidth available on the resource partition in ingress direction.")


class _CwRsrcPartVpiLo_Type(Unsigned32):
    """Custom type cwRsrcPartVpiLo based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_CwRsrcPartVpiLo_Type.__name__ = "Unsigned32"
_CwRsrcPartVpiLo_Object = MibTableColumn
cwRsrcPartVpiLo = _CwRsrcPartVpiLo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 1, 1, 11),
    _CwRsrcPartVpiLo_Type()
)
cwRsrcPartVpiLo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwRsrcPartVpiLo.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartVpiLo.setDescription("The beginning of the VPI range for this partition. Connections provisioned on this partition must have a VPI greater than or equal to this value.")


class _CwRsrcPartVpiHigh_Type(Unsigned32):
    """Custom type cwRsrcPartVpiHigh based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_CwRsrcPartVpiHigh_Type.__name__ = "Unsigned32"
_CwRsrcPartVpiHigh_Object = MibTableColumn
cwRsrcPartVpiHigh = _CwRsrcPartVpiHigh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 1, 1, 12),
    _CwRsrcPartVpiHigh_Type()
)
cwRsrcPartVpiHigh.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwRsrcPartVpiHigh.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartVpiHigh.setDescription("The end of the VPI range for this partition. Connections provisioned on this partition must have a VPI less than or equal to this value.")


class _CwRsrcPartVciLo_Type(Unsigned32):
    """Custom type cwRsrcPartVciLo based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CwRsrcPartVciLo_Type.__name__ = "Unsigned32"
_CwRsrcPartVciLo_Object = MibTableColumn
cwRsrcPartVciLo = _CwRsrcPartVciLo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 1, 1, 13),
    _CwRsrcPartVciLo_Type()
)
cwRsrcPartVciLo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwRsrcPartVciLo.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartVciLo.setDescription("The beginning of the VCI range for this partition. Connections provisioned on this partition must have VCI greater than or equal to this VCI.")


class _CwRsrcPartVciHigh_Type(Unsigned32):
    """Custom type cwRsrcPartVciHigh based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CwRsrcPartVciHigh_Type.__name__ = "Unsigned32"
_CwRsrcPartVciHigh_Object = MibTableColumn
cwRsrcPartVciHigh = _CwRsrcPartVciHigh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 1, 1, 14),
    _CwRsrcPartVciHigh_Type()
)
cwRsrcPartVciHigh.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwRsrcPartVciHigh.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartVciHigh.setDescription("The end of the VCI range reserved for this partition. Connections provisioned on this partition must have a VCI less than or equal to this VCI.")


class _CwRsrcPartGuarCon_Type(Unsigned32):
    """Custom type cwRsrcPartGuarCon based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 131072),
    )


_CwRsrcPartGuarCon_Type.__name__ = "Unsigned32"
_CwRsrcPartGuarCon_Object = MibTableColumn
cwRsrcPartGuarCon = _CwRsrcPartGuarCon_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 1, 1, 15),
    _CwRsrcPartGuarCon_Type()
)
cwRsrcPartGuarCon.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwRsrcPartGuarCon.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartGuarCon.setDescription("The guaranteed number of connections that can be configured on this partition.")


class _CwRsrcPartMaxCon_Type(Unsigned32):
    """Custom type cwRsrcPartMaxCon based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 131072),
    )


_CwRsrcPartMaxCon_Type.__name__ = "Unsigned32"
_CwRsrcPartMaxCon_Object = MibTableColumn
cwRsrcPartMaxCon = _CwRsrcPartMaxCon_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 1, 1, 16),
    _CwRsrcPartMaxCon_Type()
)
cwRsrcPartMaxCon.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwRsrcPartMaxCon.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartMaxCon.setDescription("The maximum number of connections that can be configured on this partition.")


class _CwRsrcPartUsedCon_Type(Unsigned32):
    """Custom type cwRsrcPartUsedCon based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 131072),
    )


_CwRsrcPartUsedCon_Type.__name__ = "Unsigned32"
_CwRsrcPartUsedCon_Object = MibTableColumn
cwRsrcPartUsedCon = _CwRsrcPartUsedCon_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 1, 1, 17),
    _CwRsrcPartUsedCon_Type()
)
cwRsrcPartUsedCon.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwRsrcPartUsedCon.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartUsedCon.setDescription("This is the number of connections currently in use on this partition.")


class _CwRsrcPartAvailCon_Type(Unsigned32):
    """Custom type cwRsrcPartAvailCon based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 131072),
    )


_CwRsrcPartAvailCon_Type.__name__ = "Unsigned32"
_CwRsrcPartAvailCon_Object = MibTableColumn
cwRsrcPartAvailCon = _CwRsrcPartAvailCon_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 1, 1, 18),
    _CwRsrcPartAvailCon_Type()
)
cwRsrcPartAvailCon.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwRsrcPartAvailCon.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartAvailCon.setDescription("This is the number of connections available, that can be added on this partition.")
_CwRsrcPartRowStatus_Type = RowStatus
_CwRsrcPartRowStatus_Object = MibTableColumn
cwRsrcPartRowStatus = _CwRsrcPartRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 1, 1, 19),
    _CwRsrcPartRowStatus_Type()
)
cwRsrcPartRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwRsrcPartRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartRowStatus.setDescription("This will add, delete or modify the partition. Resource partition can be created by setting this object to createAndGo(4). Row may be deleted by setting this object to destroy(6).")
_CwRsrcPartIlmiTable_Object = MibTable
cwRsrcPartIlmiTable = _CwRsrcPartIlmiTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cwRsrcPartIlmiTable.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartIlmiTable.setDescription("This is the ILMI configuration table. If the interface supports ILMI, the agent will automatically create a row in this table when a row is created in cwRsrcPartConfTable. The ILMI objects will be set with default values, i.e, with ILMI signalling disabled.")
_CwRsrcPartIlmiEntry_Object = MibTableRow
cwRsrcPartIlmiEntry = _CwRsrcPartIlmiEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 2, 1)
)
cwRsrcPartIlmiEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartID"),
)
if mibBuilder.loadTexts:
    cwRsrcPartIlmiEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartIlmiEntry.setDescription("If the interface supports ILMI, the agent will automatically create an entry in this table when a resource partition is created. By default, ILMI is disabled on resource partitions. ILMI can be enabled by setting 'cwRsrcPartIlmiEnabled' to 'true'. An entry will be deleted from this table when a corresponding resource partition entry is deleted from cwRsrcPartConfTable.")


class _CwRsrcPartIlmiEnabled_Type(TruthValue):
    """Custom type cwRsrcPartIlmiEnabled based on TruthValue"""
    defaultValue = 2


_CwRsrcPartIlmiEnabled_Type.__name__ = "TruthValue"
_CwRsrcPartIlmiEnabled_Object = MibTableColumn
cwRsrcPartIlmiEnabled = _CwRsrcPartIlmiEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 2, 1, 1),
    _CwRsrcPartIlmiEnabled_Type()
)
cwRsrcPartIlmiEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwRsrcPartIlmiEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartIlmiEnabled.setDescription("By setting the value of this object to 'true', ILMI signalling is enabled on the resource partition.")


class _CwRsrcPartSignallingVpi_Type(Integer32):
    """Custom type cwRsrcPartSignallingVpi based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_CwRsrcPartSignallingVpi_Type.__name__ = "Integer32"
_CwRsrcPartSignallingVpi_Object = MibTableColumn
cwRsrcPartSignallingVpi = _CwRsrcPartSignallingVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 2, 1, 2),
    _CwRsrcPartSignallingVpi_Type()
)
cwRsrcPartSignallingVpi.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwRsrcPartSignallingVpi.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartSignallingVpi.setDescription("Indicates the VPI on which signalling cells arrive on this resource partition.")


class _CwRsrcPartSignallingVci_Type(Integer32):
    """Custom type cwRsrcPartSignallingVci based on Integer32"""
    defaultValue = 16

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CwRsrcPartSignallingVci_Type.__name__ = "Integer32"
_CwRsrcPartSignallingVci_Object = MibTableColumn
cwRsrcPartSignallingVci = _CwRsrcPartSignallingVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 2, 1, 3),
    _CwRsrcPartSignallingVci_Type()
)
cwRsrcPartSignallingVci.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwRsrcPartSignallingVci.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartSignallingVci.setDescription("Indicates the VCI on which signalling cells arrive on this resource partition.")
_CwRsrcPartIlmiTrapEnable_Type = TruthValue
_CwRsrcPartIlmiTrapEnable_Object = MibTableColumn
cwRsrcPartIlmiTrapEnable = _CwRsrcPartIlmiTrapEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 2, 1, 4),
    _CwRsrcPartIlmiTrapEnable_Type()
)
cwRsrcPartIlmiTrapEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwRsrcPartIlmiTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartIlmiTrapEnable.setDescription("ILMI trap generation can be enabled or disabled using this object.")


class _CwRsrcPartIlmiEstablishConPollIntvl_Type(Unsigned32):
    """Custom type cwRsrcPartIlmiEstablishConPollIntvl based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CwRsrcPartIlmiEstablishConPollIntvl_Type.__name__ = "Unsigned32"
_CwRsrcPartIlmiEstablishConPollIntvl_Object = MibTableColumn
cwRsrcPartIlmiEstablishConPollIntvl = _CwRsrcPartIlmiEstablishConPollIntvl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 2, 1, 5),
    _CwRsrcPartIlmiEstablishConPollIntvl_Type()
)
cwRsrcPartIlmiEstablishConPollIntvl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwRsrcPartIlmiEstablishConPollIntvl.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartIlmiEstablishConPollIntvl.setUnits("seconds")
if mibBuilder.loadTexts:
    cwRsrcPartIlmiEstablishConPollIntvl.setReference("ATM Forum ILMI 4.0 Section 8.3.1")
if mibBuilder.loadTexts:
    cwRsrcPartIlmiEstablishConPollIntvl.setDescription("The amount of time S between successive transmissions of ILMI messages on this interface for the purpose of detecting establishment of ILMI connectivity.")


class _CwRsrcPartIlmiCheckConPollIntvl_Type(Unsigned32):
    """Custom type cwRsrcPartIlmiCheckConPollIntvl based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CwRsrcPartIlmiCheckConPollIntvl_Type.__name__ = "Unsigned32"
_CwRsrcPartIlmiCheckConPollIntvl_Object = MibTableColumn
cwRsrcPartIlmiCheckConPollIntvl = _CwRsrcPartIlmiCheckConPollIntvl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 2, 1, 6),
    _CwRsrcPartIlmiCheckConPollIntvl_Type()
)
cwRsrcPartIlmiCheckConPollIntvl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwRsrcPartIlmiCheckConPollIntvl.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartIlmiCheckConPollIntvl.setUnits("seconds")
if mibBuilder.loadTexts:
    cwRsrcPartIlmiCheckConPollIntvl.setReference("ATM Forum ILMI 4.0 Section 8.3.1")
if mibBuilder.loadTexts:
    cwRsrcPartIlmiCheckConPollIntvl.setDescription("The amount of time T between successive transmissions of ILMI messages on this interface for the purpose of detecting loss of ILMI connectivity. The distinguished value zero disables ILMI connectivity procedures on this interface.")


class _CwRsrcPartIlmiConPollInactFactor_Type(Unsigned32):
    """Custom type cwRsrcPartIlmiConPollInactFactor based on Unsigned32"""
    defaultValue = 4

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CwRsrcPartIlmiConPollInactFactor_Type.__name__ = "Unsigned32"
_CwRsrcPartIlmiConPollInactFactor_Object = MibTableColumn
cwRsrcPartIlmiConPollInactFactor = _CwRsrcPartIlmiConPollInactFactor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 2, 1, 7),
    _CwRsrcPartIlmiConPollInactFactor_Type()
)
cwRsrcPartIlmiConPollInactFactor.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwRsrcPartIlmiConPollInactFactor.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartIlmiConPollInactFactor.setReference("ATM Forum ILMI 4.0 Section 8.3.1")
if mibBuilder.loadTexts:
    cwRsrcPartIlmiConPollInactFactor.setDescription("The number K of consecutive polls on this interface for which no ILMI response message is received before ILMI connectivity is declared lost.")
_CwRsrcPartCtlrConfTable_Object = MibTable
cwRsrcPartCtlrConfTable = _CwRsrcPartCtlrConfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cwRsrcPartCtlrConfTable.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartCtlrConfTable.setDescription("This table is for configuring additional controllers to manage a resource partition.")
_CwRsrcPartCtlrConfEntry_Object = MibTableRow
cwRsrcPartCtlrConfEntry = _CwRsrcPartCtlrConfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 3, 1)
)
cwRsrcPartCtlrConfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartID"),
    (0, "CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartCtlrController"),
)
if mibBuilder.loadTexts:
    cwRsrcPartCtlrConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartCtlrConfEntry.setDescription("An entry for additional controllers to control an existing resource partition. The resource partition, identified by indices ifIndex and cwRsrcPartID, must exist in the cwRsrcPartConfTable. An entry from this table is deleted if the cwRsrcPartID associated entry from cwRsrcPartConfTable is deleted.")


class _CwRsrcPartCtlrController_Type(Unsigned32):
    """Custom type cwRsrcPartCtlrController based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CwRsrcPartCtlrController_Type.__name__ = "Unsigned32"
_CwRsrcPartCtlrController_Object = MibTableColumn
cwRsrcPartCtlrController = _CwRsrcPartCtlrController_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 3, 1, 1),
    _CwRsrcPartCtlrController_Type()
)
cwRsrcPartCtlrController.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwRsrcPartCtlrController.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartCtlrController.setDescription("This is controller identifier. One resource partition can be controlled by multiple controllers.User may want to do this to configure redundant controllers.")
_CwRsrcPartCtlrRowStatus_Type = RowStatus
_CwRsrcPartCtlrRowStatus_Object = MibTableColumn
cwRsrcPartCtlrRowStatus = _CwRsrcPartCtlrRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 1, 3, 1, 2),
    _CwRsrcPartCtlrRowStatus_Type()
)
cwRsrcPartCtlrRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwRsrcPartCtlrRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartCtlrRowStatus.setDescription("This is used to create a row in the cwRsrcPartCtlrConfTable. A redundant controller is added by setting this object to createAndGo(4). Row may be deleted by setting this object to destroy(6).")
_CwRsrcSvcAggrGrp_ObjectIdentity = ObjectIdentity
cwRsrcSvcAggrGrp = _CwRsrcSvcAggrGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 2)
)
_CwRsrcSvcAggregateTable_Object = MibTable
cwRsrcSvcAggregateTable = _CwRsrcSvcAggregateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cwRsrcSvcAggregateTable.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcSvcAggregateTable.setDescription("This table is for configuring an SVC aggregate resource within a resource partition. This provides aggregate bandwidth and VPI range within a resource partition that CAC (Call Admission Control) can dynamically allocate the required resource from it to establish a SVC connection for the incoming call. The allocated bandwidth will become available in the SVC aggregate when the call is torn down. When the required bandwidth of an incoming call exceeds the bandwidth available for SVC connection, the CAC will fail the establishment of the new call.")
_CwRsrcSvcAggregateEntry_Object = MibTableRow
cwRsrcSvcAggregateEntry = _CwRsrcSvcAggregateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 2, 1, 1)
)
cwRsrcSvcAggregateEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartID"),
)
if mibBuilder.loadTexts:
    cwRsrcSvcAggregateEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcSvcAggregateEntry.setDescription("An entry of SVC Aggregate. An SVC Aggregate is used to reserve certain bandwidth in the resource partition to be dedicated for call set-up.")


class _CwRsrcSvcAggrVpiLow_Type(Unsigned32):
    """Custom type cwRsrcSvcAggrVpiLow based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_CwRsrcSvcAggrVpiLow_Type.__name__ = "Unsigned32"
_CwRsrcSvcAggrVpiLow_Object = MibTableColumn
cwRsrcSvcAggrVpiLow = _CwRsrcSvcAggrVpiLow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 2, 1, 1, 1),
    _CwRsrcSvcAggrVpiLow_Type()
)
cwRsrcSvcAggrVpiLow.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwRsrcSvcAggrVpiLow.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcSvcAggrVpiLow.setDescription("The low end of the VPI range for this SVC aggregate. This value has to be greater than or equal to the value of cwRsrcPartVpiLo of the containing resource partition. SVC connection provisioned on this SVC aggregate must have a VPI greater than or equal to this value.")


class _CwRsrcSvcAggrVpiHigh_Type(Unsigned32):
    """Custom type cwRsrcSvcAggrVpiHigh based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_CwRsrcSvcAggrVpiHigh_Type.__name__ = "Unsigned32"
_CwRsrcSvcAggrVpiHigh_Object = MibTableColumn
cwRsrcSvcAggrVpiHigh = _CwRsrcSvcAggrVpiHigh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 2, 1, 1, 2),
    _CwRsrcSvcAggrVpiHigh_Type()
)
cwRsrcSvcAggrVpiHigh.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwRsrcSvcAggrVpiHigh.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcSvcAggrVpiHigh.setDescription("The high end of the VPI range for this SVC aggregate. This value has to be less than or equal to the value of cwRsrcPartVpiHigh of the containing resource partition. SVC connection provisioned on this SVC aggregate must have a VPI less than or equal to this value. If cwRsrcSvcAggrVpiLow and cwRsrcSvcAggrVpiHigh are equal, then only one VSI is allocated for this SVC aggregate.")


class _CwRsrcSvcAggrEgrPctBw_Type(Integer32):
    """Custom type cwRsrcSvcAggrEgrPctBw based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CwRsrcSvcAggrEgrPctBw_Type.__name__ = "Integer32"
_CwRsrcSvcAggrEgrPctBw_Object = MibTableColumn
cwRsrcSvcAggrEgrPctBw = _CwRsrcSvcAggrEgrPctBw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 2, 1, 1, 3),
    _CwRsrcSvcAggrEgrPctBw_Type()
)
cwRsrcSvcAggrEgrPctBw.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwRsrcSvcAggrEgrPctBw.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcSvcAggrEgrPctBw.setUnits("percent")
if mibBuilder.loadTexts:
    cwRsrcSvcAggrEgrPctBw.setDescription("This object indicates the percentage egress bandwidth that is used by SVC connections within the resource partition. The total egress bandwidth will be used by SVC connections within the resource partition is determined by multiplying the value of this object and cwRsrcPartEgrGuarPctBwConf and port speed (ifSpeed). Total egress bandwidth available to SVCs = ifSpeed * cwRsrcPartEgrGuarPctBwConf * cwRsrcSvcAggrEgrPctBw Note that the total egress bandwidth for all PVC connections on the resource partition plus the egress bandwidth of SVC aggregate can't be greater than the maximum egress bandwidth (cwRsrcPartEgrMaxPctBwConf) of the containing resource partition.")


class _CwRsrcSvcAggrIngPctBw_Type(Integer32):
    """Custom type cwRsrcSvcAggrIngPctBw based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CwRsrcSvcAggrIngPctBw_Type.__name__ = "Integer32"
_CwRsrcSvcAggrIngPctBw_Object = MibTableColumn
cwRsrcSvcAggrIngPctBw = _CwRsrcSvcAggrIngPctBw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 2, 1, 1, 4),
    _CwRsrcSvcAggrIngPctBw_Type()
)
cwRsrcSvcAggrIngPctBw.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwRsrcSvcAggrIngPctBw.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcSvcAggrIngPctBw.setUnits("percent")
if mibBuilder.loadTexts:
    cwRsrcSvcAggrIngPctBw.setDescription("This object indicates the percentage ingress bandwidth that is used by SVC connections within the resource partition. The total ingress bandwidth will be used by SVC connections within the resource partition is determined by multiplying the value of this object and cwRsrcPartIngGuarPctBwConf and port speed (ifSpeed). Total ingress bandwidth available to SVCs = ifSpeed * cwRsrcPartIngGuarPctBwConf * cwRsrcSvcAggrIngPctBw Note that the total ingress bandwidth for all PVC connections on the resource partition plus the ingress bandwidth of SVC aggregate can't be greater than the maximum ingress bandwidth (cwRsrcPartIngMaxPctBwConf) of the containing resource partition.")


class _CwRsrcSvcAggrChanVADTolerance_Type(Integer32):
    """Custom type cwRsrcSvcAggrChanVADTolerance based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10000),
    )


_CwRsrcSvcAggrChanVADTolerance_Type.__name__ = "Integer32"
_CwRsrcSvcAggrChanVADTolerance_Object = MibTableColumn
cwRsrcSvcAggrChanVADTolerance = _CwRsrcSvcAggrChanVADTolerance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 2, 1, 1, 5),
    _CwRsrcSvcAggrChanVADTolerance_Type()
)
cwRsrcSvcAggrChanVADTolerance.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwRsrcSvcAggrChanVADTolerance.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcSvcAggrChanVADTolerance.setUnits("0.0001")
if mibBuilder.loadTexts:
    cwRsrcSvcAggrChanVADTolerance.setDescription("The value in this object refers to the customer accepted drop rate for voice connections when the bandwidth usage exceeds allowed value. The actual range of this object is 0.0001(or 0.01%) to 1.00(or 100%). However, when the underlying CAC(Connection Admission Control) module is notified of the change in this object, then the value has to be divided by a factor of 10000.")


class _CwRsrcSvcAggrChanVADDutyCycle_Type(Integer32):
    """Custom type cwRsrcSvcAggrChanVADDutyCycle based on Integer32"""
    defaultValue = 61

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 99),
    )


_CwRsrcSvcAggrChanVADDutyCycle_Type.__name__ = "Integer32"
_CwRsrcSvcAggrChanVADDutyCycle_Object = MibTableColumn
cwRsrcSvcAggrChanVADDutyCycle = _CwRsrcSvcAggrChanVADDutyCycle_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 2, 1, 1, 6),
    _CwRsrcSvcAggrChanVADDutyCycle_Type()
)
cwRsrcSvcAggrChanVADDutyCycle.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwRsrcSvcAggrChanVADDutyCycle.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcSvcAggrChanVADDutyCycle.setUnits("0.01")
if mibBuilder.loadTexts:
    cwRsrcSvcAggrChanVADDutyCycle.setDescription("This object refers to the talk-spurts duty cycle. The actual range of this object is 0.01(or 1%) to 0.99(or 99%). When the value of this object is to be passed to underlying CAC module this value has to be divided by 100.")
_CwRsrcSvcAggrRowStatus_Type = RowStatus
_CwRsrcSvcAggrRowStatus_Object = MibTableColumn
cwRsrcSvcAggrRowStatus = _CwRsrcSvcAggrRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 1, 2, 1, 1, 7),
    _CwRsrcSvcAggrRowStatus_Type()
)
cwRsrcSvcAggrRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwRsrcSvcAggrRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcSvcAggrRowStatus.setDescription("When an entry of the table is created, the following objects are mandatory: cwRsrcSvcAggrVpiLow cwRsrcSvcAggrVpiHigh cwRsrcSvcAggrEgrPctBw cwRsrcSvcAggrIngPctBw ")
_CwRsrcPartMIBConformance_ObjectIdentity = ObjectIdentity
cwRsrcPartMIBConformance = _CwRsrcPartMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 3)
)
_CwRsrcPartMIBCompliances_ObjectIdentity = ObjectIdentity
cwRsrcPartMIBCompliances = _CwRsrcPartMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 3, 1)
)
_CwRsrcPartMIBGroups_ObjectIdentity = ObjectIdentity
cwRsrcPartMIBGroups = _CwRsrcPartMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 3, 2)
)

# Managed Objects groups

cwRsrcPartMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 3, 2, 1)
)
cwRsrcPartMIBGroup.setObjects(
      *(("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartController"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartEgrGuarPctBwConf"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartEgrMaxPctBwConf"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartIngGuarPctBwConf"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartIngMaxPctBwConf"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartEgrPctBwAvail"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartIngPctBwAvail"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartEgrPctBwUsed"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartIngPctBwUsed"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartVpiLo"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartVpiHigh"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartVciLo"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartVciHigh"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartGuarCon"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartMaxCon"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartUsedCon"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartAvailCon"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartRowStatus"))
)
if mibBuilder.loadTexts:
    cwRsrcPartMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartMIBGroup.setDescription("These are objects related to Resource partition group.")

cwRsrcPartIlmiMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 3, 2, 2)
)
cwRsrcPartIlmiMIBGroup.setObjects(
      *(("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartIlmiEnabled"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartSignallingVpi"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartSignallingVci"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartIlmiTrapEnable"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartIlmiEstablishConPollIntvl"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartIlmiCheckConPollIntvl"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartIlmiConPollInactFactor"))
)
if mibBuilder.loadTexts:
    cwRsrcPartIlmiMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartIlmiMIBGroup.setDescription("These are objects related to Ilmi configuration on a Resource partition.")

cwRsrcPartMappingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 3, 2, 3)
)
cwRsrcPartMappingGroup.setObjects(
    ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartCtlrRowStatus")
)
if mibBuilder.loadTexts:
    cwRsrcPartMappingGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcPartMappingGroup.setDescription("These are objects used to configure redundant controllers for resource partitions.")

cwRsrcSvcAggrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 3, 2, 4)
)
cwRsrcSvcAggrGroup.setObjects(
      *(("CISCO-WAN-RSRC-PART-MIB", "cwRsrcSvcAggrVpiLow"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcSvcAggrVpiHigh"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcSvcAggrEgrPctBw"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcSvcAggrIngPctBw"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcSvcAggrChanVADTolerance"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcSvcAggrChanVADDutyCycle"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcSvcAggrRowStatus"))
)
if mibBuilder.loadTexts:
    cwRsrcSvcAggrGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwRsrcSvcAggrGroup.setDescription("These are objects used to configure SVC aggregate within resource partitions.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cwRsrcPartMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 3, 1, 1)
)
cwRsrcPartMIBCompliance.setObjects(
      *(("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartMIBGroup"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartIlmiMIBGroup"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartMappingGroup"))
)
if mibBuilder.loadTexts:
    cwRsrcPartMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cwRsrcPartMIBCompliance.setDescription("The Compliance statement for Resource partition management group.")

cwRsrcPartMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 125, 3, 1, 2)
)
cwRsrcPartMIBComplianceRev1.setObjects(
      *(("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartMIBGroup"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartIlmiMIBGroup"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcPartMappingGroup"),
        ("CISCO-WAN-RSRC-PART-MIB", "cwRsrcSvcAggrGroup"))
)
if mibBuilder.loadTexts:
    cwRsrcPartMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwRsrcPartMIBComplianceRev1.setDescription("The Compliance statement for Resource partition management group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-RSRC-PART-MIB",
    **{"ciscoWANRsrcPartMIB": ciscoWANRsrcPartMIB,
       "ciscoWANRsrcPartMIBObjects": ciscoWANRsrcPartMIBObjects,
       "cwRsrcPartConfGrp": cwRsrcPartConfGrp,
       "cwRsrcPartConfTable": cwRsrcPartConfTable,
       "cwRsrcPartConfEntry": cwRsrcPartConfEntry,
       "cwRsrcPartID": cwRsrcPartID,
       "cwRsrcPartController": cwRsrcPartController,
       "cwRsrcPartEgrGuarPctBwConf": cwRsrcPartEgrGuarPctBwConf,
       "cwRsrcPartEgrMaxPctBwConf": cwRsrcPartEgrMaxPctBwConf,
       "cwRsrcPartIngGuarPctBwConf": cwRsrcPartIngGuarPctBwConf,
       "cwRsrcPartIngMaxPctBwConf": cwRsrcPartIngMaxPctBwConf,
       "cwRsrcPartEgrPctBwUsed": cwRsrcPartEgrPctBwUsed,
       "cwRsrcPartIngPctBwUsed": cwRsrcPartIngPctBwUsed,
       "cwRsrcPartEgrPctBwAvail": cwRsrcPartEgrPctBwAvail,
       "cwRsrcPartIngPctBwAvail": cwRsrcPartIngPctBwAvail,
       "cwRsrcPartVpiLo": cwRsrcPartVpiLo,
       "cwRsrcPartVpiHigh": cwRsrcPartVpiHigh,
       "cwRsrcPartVciLo": cwRsrcPartVciLo,
       "cwRsrcPartVciHigh": cwRsrcPartVciHigh,
       "cwRsrcPartGuarCon": cwRsrcPartGuarCon,
       "cwRsrcPartMaxCon": cwRsrcPartMaxCon,
       "cwRsrcPartUsedCon": cwRsrcPartUsedCon,
       "cwRsrcPartAvailCon": cwRsrcPartAvailCon,
       "cwRsrcPartRowStatus": cwRsrcPartRowStatus,
       "cwRsrcPartIlmiTable": cwRsrcPartIlmiTable,
       "cwRsrcPartIlmiEntry": cwRsrcPartIlmiEntry,
       "cwRsrcPartIlmiEnabled": cwRsrcPartIlmiEnabled,
       "cwRsrcPartSignallingVpi": cwRsrcPartSignallingVpi,
       "cwRsrcPartSignallingVci": cwRsrcPartSignallingVci,
       "cwRsrcPartIlmiTrapEnable": cwRsrcPartIlmiTrapEnable,
       "cwRsrcPartIlmiEstablishConPollIntvl": cwRsrcPartIlmiEstablishConPollIntvl,
       "cwRsrcPartIlmiCheckConPollIntvl": cwRsrcPartIlmiCheckConPollIntvl,
       "cwRsrcPartIlmiConPollInactFactor": cwRsrcPartIlmiConPollInactFactor,
       "cwRsrcPartCtlrConfTable": cwRsrcPartCtlrConfTable,
       "cwRsrcPartCtlrConfEntry": cwRsrcPartCtlrConfEntry,
       "cwRsrcPartCtlrController": cwRsrcPartCtlrController,
       "cwRsrcPartCtlrRowStatus": cwRsrcPartCtlrRowStatus,
       "cwRsrcSvcAggrGrp": cwRsrcSvcAggrGrp,
       "cwRsrcSvcAggregateTable": cwRsrcSvcAggregateTable,
       "cwRsrcSvcAggregateEntry": cwRsrcSvcAggregateEntry,
       "cwRsrcSvcAggrVpiLow": cwRsrcSvcAggrVpiLow,
       "cwRsrcSvcAggrVpiHigh": cwRsrcSvcAggrVpiHigh,
       "cwRsrcSvcAggrEgrPctBw": cwRsrcSvcAggrEgrPctBw,
       "cwRsrcSvcAggrIngPctBw": cwRsrcSvcAggrIngPctBw,
       "cwRsrcSvcAggrChanVADTolerance": cwRsrcSvcAggrChanVADTolerance,
       "cwRsrcSvcAggrChanVADDutyCycle": cwRsrcSvcAggrChanVADDutyCycle,
       "cwRsrcSvcAggrRowStatus": cwRsrcSvcAggrRowStatus,
       "cwRsrcPartMIBConformance": cwRsrcPartMIBConformance,
       "cwRsrcPartMIBCompliances": cwRsrcPartMIBCompliances,
       "cwRsrcPartMIBCompliance": cwRsrcPartMIBCompliance,
       "cwRsrcPartMIBComplianceRev1": cwRsrcPartMIBComplianceRev1,
       "cwRsrcPartMIBGroups": cwRsrcPartMIBGroups,
       "cwRsrcPartMIBGroup": cwRsrcPartMIBGroup,
       "cwRsrcPartIlmiMIBGroup": cwRsrcPartIlmiMIBGroup,
       "cwRsrcPartMappingGroup": cwRsrcPartMappingGroup,
       "cwRsrcSvcAggrGroup": cwRsrcSvcAggrGroup}
)
