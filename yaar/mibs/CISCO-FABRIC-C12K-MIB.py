# SNMP MIB module (CISCO-FABRIC-C12K-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FABRIC-C12K-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:17:19 2026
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

(EntPhysicalIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "EntPhysicalIndexOrZero")

(PhysicalIndex,
 entPhysicalIndex,
 entPhysicalName) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "PhysicalIndex",
    "entPhysicalIndex",
    "entPhysicalName")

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

ciscoFabricC12kMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 281)
)
if mibBuilder.loadTexts:
    ciscoFabricC12kMIB.setRevisions(
        ("2002-09-20 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoFabricC12kMIB.setLastUpdated("200209200000Z")
if mibBuilder.loadTexts:
    ciscoFabricC12kMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoFabricC12kMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: gsr-netman@cisco.com")
if mibBuilder.loadTexts:
    ciscoFabricC12kMIB.setDescription("Cisco Fabric MIB module for c12000 series of routers. This MIB module is used for managing/tracking the c12000 fabric entities and fabric related configuration, status and statistics information. C12000 fabric architecture is based on NxN non-blocking crossbar switch fabric, where N stands for the maximum number of LCs that can be supported in the chassis (this includes the RP). The connections through the switch fabric is controlled by a scheduler (CSC), the CSC accepts transmission requests from line cards, issues grants to access the fabric, and provides a reference clock to all the cards in the system to synchronize data transfer across the crossbar. Some of the error status objects in the MIB are read-clear, that is the value of the object is cleared on a query of the object. Details about the various fabric related attributes specified in the MIB could be found at following link, http://www.cisco.com/warp/public/108/hwts_12000_22281.html Acronyms and terms used in the MIB module: GSR - Gigabit Switch Router. RP - Route Processor. LC - Line Card. SFC - Switch Fabric Card. CRC - Cyclic Redundancy Check. CSC - Clock Scheduler Card. CiscoCell - The unit of data that is exchanged between line cards through the switch fabric. FIA - Fabric Interface Asic, this Asic resides on the line card and is used to interface line card and switch fabric. ToFabFIA - Represents the ToFabric FIA, FIA which transmits data from the line card to the fabric. FrFabFIA - Represents the From Fabric FIA, FIA which receives data from the fabric. SCA - Scheduler Control Asic, this Asic resides on each CSC and is used to arbitrate among the line card requests to transmit CiscoCells through the switch fabric. Xbar - Crossbar Switch Asic, this Asic resides on each fabric card and provides the functionality of a crossbar switch. SLI - Serial Link interface block, this block resides on the FIA on the line cards and the Xbar and SCA on the switch fabric. The functionality of SLI is to interface the linecards and fabric cards. BMA - Buffer Manager Asic, this Asic is located on a Pre OC-192 linecard. It provides the packet buffering and buffer queue management. MCC - Memory Communication Controller Asic, this Asic is located on a OC-192 linecard and is an enhanced packet buffer Asic. MCC captures the data and control path information for packets destined to all line cards in the system. On the receive side MCC interfaces with the Rx Asic where the packets are looked up and sent to the MCC for buffering. On the transmit side it interfaces with the ToFabFIA where packets arrived from MCC will be segmented into CiscoCells before being sent across the fabric. CSAR - Cisco Cell Segmentation And Reassembly, The name of an FPGA used on the RP which handles traffic between the processor and switch fabric. Request - A signal sent by a FIA (on a line card) to the SCA (on Master CSC) requesting a switch connection to a output linecard as an intent to transmit CiscoCells across. Grant - A signal sent by the SCA to a FIA (on a line card) granting a switch connection which was requested by the FIA. SRAM - Static Random Access Memory. LOS - Loss Of Signal. FPGA - Field Programmable Gate Array.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CfcFabricConfigMode(TextualConvention, Integer32):
    status = "current"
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
        *(("invalidMode", 1),
          ("quarterBwNonRedundant", 2),
          ("quarterBwRedundant", 3),
          ("fullBwNonRedundant", 4),
          ("fullBwRedundant", 5))
    )

    if mibBuilder.loadTexts:
        description = "An enumerated value that provides the current bandwidth and redundancy configuration of the fabric. The c12000 can have the following fabric configurations based on the number of fabric cards present in the system. 1) Invalid configuration mode, this mode indicates that the current fabric mode is invalid, this may be due to insufficient number of CSC or SFC cards in the system. 2) Quarter bandwidth non-redundant mode, this mode indicates that the bandwidth supported per slot by the switch is 1/4 th of the full bandwidth and there is no redundancy for the fabric failure. 3) Quarter bandwidth redundant mode, this mode indicates that the bandwidth supported per slot by the switch is 1/4 th of the full bandwidth and there is redundancy for the fabric failure. 4) Full bandwidth non-redundant mode, this mode indicates that the full bandwidth is supported per slot by the switch and there is no redundancy for the fabric failure. 5) Full bandwidth redundant mode, this mode indicates that the full bandwidth is supported per slot by the switch and there is redundancy for the fabric failure. Quarter bandwidth modes are applicable only for the systems with pre-OC192 fabric cards."


class CfcFabricFiaState(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("halted", 2))
    )

    if mibBuilder.loadTexts:
        description = "Provides the current state of the FIA. active - FIA is currently active. halted - On reaching a test point for errors on FIA, the FIA will be moved to halted state. On clearance of the error state the FIA will be moved back to active state."


class CfcScaInterrupts(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("lossOfSync", 0),
          ("parityError", 1),
          ("overflow", 2))
    )
    if mibBuilder.loadTexts:
        description = "Indicates different alarm conditions in the SCA. lossOfSync (0) -- Interrupt caused by a loss-of-sync detection by SCA. parityError (1) -- Interrupt caused by a request parity error detection by SCA. overflow (2) -- Interrupt caused by a request overflow detection."


class CfcSlotMask(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "Each bit in this value is used to represent a module, where the bit position represents the slot number of the module. Ex: To represent a module which is in slot 1, the bit position 1 in the octet string is set."


# MIB Managed Objects in the order of their OIDs

_CiscoFabricC12kMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoFabricC12kMIBNotifs = _CiscoFabricC12kMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 0)
)
_CiscoFabricC12kMIBObjects_ObjectIdentity = ObjectIdentity
ciscoFabricC12kMIBObjects = _CiscoFabricC12kMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1)
)
_CfcGeneric_ObjectIdentity = ObjectIdentity
cfcGeneric = _CfcGeneric_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1)
)
_CfcGenericGlobal_ObjectIdentity = ObjectIdentity
cfcGenericGlobal = _CfcGenericGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 1)
)
_CfcGenericGlobalFabConfigMode_Type = CfcFabricConfigMode
_CfcGenericGlobalFabConfigMode_Object = MibScalar
cfcGenericGlobalFabConfigMode = _CfcGenericGlobalFabConfigMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 1, 1),
    _CfcGenericGlobalFabConfigMode_Type()
)
cfcGenericGlobalFabConfigMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcGenericGlobalFabConfigMode.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericGlobalFabConfigMode.setDescription("This object gives the current bandwidth and redundancy configuration of fabric in the system.")
_CfcGenericGlobalFabMasterSched_Type = EntPhysicalIndexOrZero
_CfcGenericGlobalFabMasterSched_Object = MibScalar
cfcGenericGlobalFabMasterSched = _CfcGenericGlobalFabMasterSched_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 1, 2),
    _CfcGenericGlobalFabMasterSched_Type()
)
cfcGenericGlobalFabMasterSched.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcGenericGlobalFabMasterSched.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericGlobalFabMasterSched.setDescription("This object gives the entPhysicalIndex of the master scheduler fabric card in the system. If there is no master scheduler card then this object will return the value zero.")
_CfcGenericFab_ObjectIdentity = ObjectIdentity
cfcGenericFab = _CfcGenericFab_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 2)
)
_CfcGenericFabToFabTable_Object = MibTable
cfcGenericFabToFabTable = _CfcGenericFabToFabTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cfcGenericFabToFabTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericFabToFabTable.setDescription("A table providing ToFabFIA statistics and information in the managed system.")
_CfcGenericFabToFabEntry_Object = MibTableRow
cfcGenericFabToFabEntry = _CfcGenericFabToFabEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 2, 1, 1)
)
cfcGenericFabToFabEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cfcGenericFabToFabEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericFabToFabEntry.setDescription("An entry providing various ToFabFIA statistics and information of the associated linecard identified by entPhysicalIndex.")
_CfcGenericFabToFabState_Type = CfcFabricFiaState
_CfcGenericFabToFabState_Object = MibTableColumn
cfcGenericFabToFabState = _CfcGenericFabToFabState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 2, 1, 1, 1),
    _CfcGenericFabToFabState_Type()
)
cfcGenericFabToFabState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcGenericFabToFabState.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericFabToFabState.setDescription("Indicates the current state of the ToFabFIA. active - ToFabFIA is currently active. On reaching a test point for the FIA errors, the ToFabFIA will be moved to halted state.")
_CfcGenericFabToFabGrantPEs_Type = Counter32
_CfcGenericFabToFabGrantPEs_Object = MibTableColumn
cfcGenericFabToFabGrantPEs = _CfcGenericFabToFabGrantPEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 2, 1, 1, 2),
    _CfcGenericFabToFabGrantPEs_Type()
)
cfcGenericFabToFabGrantPEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcGenericFabToFabGrantPEs.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericFabToFabGrantPEs.setDescription("Count of parity errors detected by the ToFabFIA on the grant lines to SCA.")
_CfcGenericFabToFabRequestPEs_Type = Counter32
_CfcGenericFabToFabRequestPEs_Object = MibTableColumn
cfcGenericFabToFabRequestPEs = _CfcGenericFabToFabRequestPEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 2, 1, 1, 3),
    _CfcGenericFabToFabRequestPEs_Type()
)
cfcGenericFabToFabRequestPEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcGenericFabToFabRequestPEs.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericFabToFabRequestPEs.setDescription("Count of parity errors detected by the ToFabFIA on the request lines to SCA. These errors are detected by the SCA and fed back to the ToFabFIA.")
_CfcGenericFabToFabCellFifoPEs_Type = Counter32
_CfcGenericFabToFabCellFifoPEs_Object = MibTableColumn
cfcGenericFabToFabCellFifoPEs = _CfcGenericFabToFabCellFifoPEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 2, 1, 1, 4),
    _CfcGenericFabToFabCellFifoPEs_Type()
)
cfcGenericFabToFabCellFifoPEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcGenericFabToFabCellFifoPEs.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericFabToFabCellFifoPEs.setDescription("Count of cell parity errors detected by the ToFabFIA while dequeuing cells from the cell fifo.")
_CfcGenericFabFrFabTable_Object = MibTable
cfcGenericFabFrFabTable = _CfcGenericFabFrFabTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cfcGenericFabFrFabTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericFabFrFabTable.setDescription("A table providing FrFabFIA information in the managed system.")
_CfcGenericFabFrFabEntry_Object = MibTableRow
cfcGenericFabFrFabEntry = _CfcGenericFabFrFabEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 2, 2, 1)
)
cfcGenericFabFrFabEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cfcGenericFabFrFabEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericFabFrFabEntry.setDescription("An entry providing FrFabFIA information of the associated linecard identified by entPhysicalIndex.")
_CfcGenericFabFrFabState_Type = CfcFabricFiaState
_CfcGenericFabFrFabState_Object = MibTableColumn
cfcGenericFabFrFabState = _CfcGenericFabFrFabState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 2, 2, 1, 1),
    _CfcGenericFabFrFabState_Type()
)
cfcGenericFabFrFabState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcGenericFabFrFabState.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericFabFrFabState.setDescription("Indicates the current state of the FrFabFIA. active - FrFabFIA is currently active. On reaching a test point for the FIA errors, the FrFabFIA will be moved to halted state")
_CfcGenericFabFrFabSliTable_Object = MibTable
cfcGenericFabFrFabSliTable = _CfcGenericFabFrFabSliTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cfcGenericFabFrFabSliTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericFabFrFabSliTable.setDescription("A table providing per serial link information maintained by the FrFabFIA in the managed system.")
_CfcGenericFabFrFabSliEntry_Object = MibTableRow
cfcGenericFabFrFabSliEntry = _CfcGenericFabFrFabSliEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 2, 3, 1)
)
cfcGenericFabFrFabSliEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-FABRIC-C12K-MIB", "cfcGenericFabFrFabSliFabIndex"),
)
if mibBuilder.loadTexts:
    cfcGenericFabFrFabSliEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericFabFrFabSliEntry.setDescription("An entry providing per serial link information maintained by the FrFabFIA on an associated linecard.")
_CfcGenericFabFrFabSliFabIndex_Type = PhysicalIndex
_CfcGenericFabFrFabSliFabIndex_Object = MibTableColumn
cfcGenericFabFrFabSliFabIndex = _CfcGenericFabFrFabSliFabIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 2, 3, 1, 1),
    _CfcGenericFabFrFabSliFabIndex_Type()
)
cfcGenericFabFrFabSliFabIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfcGenericFabFrFabSliFabIndex.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericFabFrFabSliFabIndex.setDescription("The entPhysicalIndex of the switch fabric cards (CSC/SFC) present in the monitored system.")
_CfcGenericFabFrFabSliLOSErrors_Type = Counter32
_CfcGenericFabFrFabSliLOSErrors_Object = MibTableColumn
cfcGenericFabFrFabSliLOSErrors = _CfcGenericFabFrFabSliLOSErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 2, 3, 1, 2),
    _CfcGenericFabFrFabSliLOSErrors_Type()
)
cfcGenericFabFrFabSliLOSErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcGenericFabFrFabSliLOSErrors.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericFabFrFabSliLOSErrors.setDescription("Count of LOS errors detected by the FrFabFIA on the serial link to the fabric card identified by cfcGenericFabFrFabSliFabIndex.")
_CfcGenericFabFrFabSliCRCErrors_Type = Counter32
_CfcGenericFabFrFabSliCRCErrors_Object = MibTableColumn
cfcGenericFabFrFabSliCRCErrors = _CfcGenericFabFrFabSliCRCErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 2, 3, 1, 3),
    _CfcGenericFabFrFabSliCRCErrors_Type()
)
cfcGenericFabFrFabSliCRCErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcGenericFabFrFabSliCRCErrors.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericFabFrFabSliCRCErrors.setDescription("Count of CRC errors detected by the FrFabFIA on the serial link to the fabric card identified by cfcGenericFabFrFabSliFabIndex.")


class _CfcGenericFabFrFabSliLOSState_Type(Integer32):
    """Custom type cfcGenericFabFrFabSliLOSState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("losOff", 1),
          ("losOn", 2))
    )


_CfcGenericFabFrFabSliLOSState_Type.__name__ = "Integer32"
_CfcGenericFabFrFabSliLOSState_Object = MibTableColumn
cfcGenericFabFrFabSliLOSState = _CfcGenericFabFrFabSliLOSState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 2, 3, 1, 4),
    _CfcGenericFabFrFabSliLOSState_Type()
)
cfcGenericFabFrFabSliLOSState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcGenericFabFrFabSliLOSState.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericFabFrFabSliLOSState.setDescription("State of LOS detection as enabled on FrFabFIA (identified by entPhysicalIndex) for the serial link to the switch fabric card identified by cfcGenericFabFrFabSliFabIndex. Value is either, (1) losOff (2) losOn A losOff state normally indicates that the FrFabFIA has detected a state of persisting LOS on the serial link and has disabled LOS detection for that serial link.")
_CfcGenericSca_ObjectIdentity = ObjectIdentity
cfcGenericSca = _CfcGenericSca_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 3)
)
_CfcGenericScaTable_Object = MibTable
cfcGenericScaTable = _CfcGenericScaTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cfcGenericScaTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericScaTable.setDescription("A table providing SCA statistics and information in the managed system.")
_CfcGenericScaEntry_Object = MibTableRow
cfcGenericScaEntry = _CfcGenericScaEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 3, 1, 1)
)
cfcGenericScaEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cfcGenericScaEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericScaEntry.setDescription("An entry providing various statistics and information of SCA on an associated CSC identified by the respective entPhysicalIndex.")
_CfcGenericScaIdentifier_Type = SnmpAdminString
_CfcGenericScaIdentifier_Object = MibTableColumn
cfcGenericScaIdentifier = _CfcGenericScaIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 3, 1, 1, 1),
    _CfcGenericScaIdentifier_Type()
)
cfcGenericScaIdentifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcGenericScaIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericScaIdentifier.setDescription("The vendor-specific identifier string of SCA ASIC. This identifier generally includes the revision number and the manufacturing part number of SCA.")
_CfcGenericScaIntrStatus_Type = CfcScaInterrupts
_CfcGenericScaIntrStatus_Object = MibTableColumn
cfcGenericScaIntrStatus = _CfcGenericScaIntrStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 3, 1, 1, 2),
    _CfcGenericScaIntrStatus_Type()
)
cfcGenericScaIntrStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcGenericScaIntrStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericScaIntrStatus.setDescription("Gives the status/occurrence of different alarm conditions in the SCA. This object is a read-clear object, that is the value of the object is cleared on every read.")
_CfcGenericScaIntrsEnabled_Type = CfcScaInterrupts
_CfcGenericScaIntrsEnabled_Object = MibTableColumn
cfcGenericScaIntrsEnabled = _CfcGenericScaIntrsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 3, 1, 1, 3),
    _CfcGenericScaIntrsEnabled_Type()
)
cfcGenericScaIntrsEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcGenericScaIntrsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericScaIntrsEnabled.setDescription("Gives the list of different alarm conditions enabled to be generated by the SCA.")


class _CfcGenericScaConfig_Type(Bits):
    """Custom type cfcGenericScaConfig based on Bits"""
    namedValues = NamedValues(
        *(("quarterBandwidth", 0),
          ("halfBandwidth", 1),
          ("fullBandwidth", 2),
          ("enableParity", 3),
          ("priMcast", 4),
          ("priUnicast", 5),
          ("priAlternating", 6),
          ("earlyIntrOnLOS", 7),
          ("noEarlyIntrOnLOS", 8),
          ("forceXbarParityXer", 9),
          ("forceGrantParityXer", 10),
          ("unicastAcceptMode", 11),
          ("forceXbarCrcOnCtlLink0", 12),
          ("forceXbarCrcOnCtlLink1", 13),
          ("forceXbarCrcOnCtlLink2", 14),
          ("forceXbarCrcOnCtlLink3", 15))
    )

_CfcGenericScaConfig_Type.__name__ = "Bits"
_CfcGenericScaConfig_Object = MibTableColumn
cfcGenericScaConfig = _CfcGenericScaConfig_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 3, 1, 1, 4),
    _CfcGenericScaConfig_Type()
)
cfcGenericScaConfig.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcGenericScaConfig.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericScaConfig.setDescription("Gives the current configuration of the SCA ASIC. quarterBandwidth (0) -- 1/4th of the full bandwidth is supported per slot by the switch. halfBandwidth (1) -- 1/2th of the full bandwidth is supported per slot by the switch. fullBandwidth (2) -- Full bandwidth is supported per slot by the switch. enableParity (3) -- Parity handling by SCA is enabled. priMcast (4) -- Priority of Multicast requests is greater then Unicast requests. priUnicast (5) -- Priority of Unicast requests is greater then Multicast requests. priAlternating (6) -- Alternate the priority between pri-mcast and pri-unicast modes every cell clock. earlyIntrOnLOS (7) -- Cause early interrupt on loss-of-sync error. noEarlyIntrOnLOS (8) -- Allow time to resync on loss-of-sync error. forceXbarParityXer (9) -- Force bad parity on xbar on every cell clock. forceGrantParityXer (10) -- Force bad partity on grant to every line card. unicastAcceptMode (11) -- Enable unicast accept pointer updating only on cell periods when Unicast has higher priority over multicast. forceXbarCrcOnCtlLink0 (12)-- Force CRC error on Xbar control link 0. forceXbarCrcOnCtlLink0 (13)-- Force CRC error on Xbar control link 1. forceXbarCrcOnCtlLink0 (14)-- Force CRC error on Xbar control link 2. forceXbarCrcOnCtlLink0 (15)-- Force CRC error on Xbar control link 3.")
_CfcGenericScaPELog_Type = CfcSlotMask
_CfcGenericScaPELog_Object = MibTableColumn
cfcGenericScaPELog = _CfcGenericScaPELog_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 3, 1, 1, 5),
    _CfcGenericScaPELog_Type()
)
cfcGenericScaPELog.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcGenericScaPELog.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericScaPELog.setDescription("Indicates the modules which caused the parity error and resulted in an interrupt. The corresponding bit is set on occurrence of parity error for a module. This object is a read-clear object, that is the value of the object is cleared on every read.")
_CfcGenericScaFifoOverflowLog_Type = CfcSlotMask
_CfcGenericScaFifoOverflowLog_Object = MibTableColumn
cfcGenericScaFifoOverflowLog = _CfcGenericScaFifoOverflowLog_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 3, 1, 1, 6),
    _CfcGenericScaFifoOverflowLog_Type()
)
cfcGenericScaFifoOverflowLog.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcGenericScaFifoOverflowLog.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericScaFifoOverflowLog.setDescription("Indicates the modules which caused an overflow at the request fifo and resulted in an interrupt. The corresponding bit is set on occurrence of fifo overflow for a module. This object is a read-clear object, that is the value of the object is cleared on every read.")
_CfcGenericScaLCsEnabled_Type = CfcSlotMask
_CfcGenericScaLCsEnabled_Object = MibTableColumn
cfcGenericScaLCsEnabled = _CfcGenericScaLCsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 3, 1, 1, 7),
    _CfcGenericScaLCsEnabled_Type()
)
cfcGenericScaLCsEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcGenericScaLCsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericScaLCsEnabled.setDescription("Indicates the modules which are present and the SCA has been configured to start accepting requests from this module.")
_CfcGenericScaForcedBackPressure_Type = CfcSlotMask
_CfcGenericScaForcedBackPressure_Object = MibTableColumn
cfcGenericScaForcedBackPressure = _CfcGenericScaForcedBackPressure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 3, 1, 1, 8),
    _CfcGenericScaForcedBackPressure_Type()
)
cfcGenericScaForcedBackPressure.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcGenericScaForcedBackPressure.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericScaForcedBackPressure.setDescription("Indicates the linecards which exerted backpressure. SCA will not grant Xbar connection to these linecards.")
_CfcGenericScaOc192LCsPresent_Type = CfcSlotMask
_CfcGenericScaOc192LCsPresent_Object = MibTableColumn
cfcGenericScaOc192LCsPresent = _CfcGenericScaOc192LCsPresent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 3, 1, 1, 9),
    _CfcGenericScaOc192LCsPresent_Type()
)
cfcGenericScaOc192LCsPresent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcGenericScaOc192LCsPresent.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericScaOc192LCsPresent.setDescription("Indicates the OC192 linecards present in the monitored system. The corresponding bit is set for each linecard present, indicating the postion.")
_CfcGenericScaPreOc192LCsPresent_Type = CfcSlotMask
_CfcGenericScaPreOc192LCsPresent_Object = MibTableColumn
cfcGenericScaPreOc192LCsPresent = _CfcGenericScaPreOc192LCsPresent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 3, 1, 1, 10),
    _CfcGenericScaPreOc192LCsPresent_Type()
)
cfcGenericScaPreOc192LCsPresent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcGenericScaPreOc192LCsPresent.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericScaPreOc192LCsPresent.setDescription("Indicates the Pre-OC192 linecards present in the monitored system. The corresponding bit is set for each linecard present, indicating the position.")
_CfcGenericXbar_ObjectIdentity = ObjectIdentity
cfcGenericXbar = _CfcGenericXbar_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 4)
)
_CfcGenericXbarTable_Object = MibTable
cfcGenericXbarTable = _CfcGenericXbarTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cfcGenericXbarTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericXbarTable.setDescription("A table providing Xbar information in the managed system.")
_CfcGenericXbarEntry_Object = MibTableRow
cfcGenericXbarEntry = _CfcGenericXbarEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 4, 1, 1)
)
cfcGenericXbarEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cfcGenericXbarEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericXbarEntry.setDescription("An entry providing Xbar information on an associated fabric card identified by entPhysicalIndex.")
_CfcGenericXbarIdentifier_Type = SnmpAdminString
_CfcGenericXbarIdentifier_Object = MibTableColumn
cfcGenericXbarIdentifier = _CfcGenericXbarIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 1, 4, 1, 1, 1),
    _CfcGenericXbarIdentifier_Type()
)
cfcGenericXbarIdentifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcGenericXbarIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    cfcGenericXbarIdentifier.setDescription("The vendor-specific identifier string of Xbar ASIC. This identifier generally includes the revision number and the manufacturing part number of Xbar.")
_CfcPreOc192_ObjectIdentity = ObjectIdentity
cfcPreOc192 = _CfcPreOc192_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2)
)
_CfcPreOc192Fab_ObjectIdentity = ObjectIdentity
cfcPreOc192Fab = _CfcPreOc192Fab_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 1)
)
_CfcPreOc192FabToFabTable_Object = MibTable
cfcPreOc192FabToFabTable = _CfcPreOc192FabToFabTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    cfcPreOc192FabToFabTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192FabToFabTable.setDescription("A table providing pre-OC192 ToFabFIA statistics and information in the managed system.")
_CfcPreOc192FabToFabEntry_Object = MibTableRow
cfcPreOc192FabToFabEntry = _CfcPreOc192FabToFabEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 1, 1, 1)
)
cfcPreOc192FabToFabEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cfcPreOc192FabToFabEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192FabToFabEntry.setDescription("An entry providing various statistics and counters of pre-OC192 ToFabFIA on an associated linecard identified by entPhysicalIndex.")
_CfcPreOc192FabToFabScaLosts_Type = Counter32
_CfcPreOc192FabToFabScaLosts_Object = MibTableColumn
cfcPreOc192FabToFabScaLosts = _CfcPreOc192FabToFabScaLosts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 1, 1, 1, 1),
    _CfcPreOc192FabToFabScaLosts_Type()
)
cfcPreOc192FabToFabScaLosts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcPreOc192FabToFabScaLosts.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192FabToFabScaLosts.setDescription("Indicates the number of times the ToFabFIA lost contact with SCA(scheduler controller Asic) on master CSC.")
_CfcPreOc192FabToFabUCFifoOvFlws_Type = Counter32
_CfcPreOc192FabToFabUCFifoOvFlws_Object = MibTableColumn
cfcPreOc192FabToFabUCFifoOvFlws = _CfcPreOc192FabToFabUCFifoOvFlws_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 1, 1, 1, 2),
    _CfcPreOc192FabToFabUCFifoOvFlws_Type()
)
cfcPreOc192FabToFabUCFifoOvFlws.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcPreOc192FabToFabUCFifoOvFlws.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192FabToFabUCFifoOvFlws.setDescription("Count of unicast fifo overflow errors on the ToFabFIA. Problems between BMA/CSAR and the ToFabFIA may be one of the reasons for these errors.")
_CfcPreOc192FabToFabUCFifoUnFlws_Type = Counter32
_CfcPreOc192FabToFabUCFifoUnFlws_Object = MibTableColumn
cfcPreOc192FabToFabUCFifoUnFlws = _CfcPreOc192FabToFabUCFifoUnFlws_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 1, 1, 1, 3),
    _CfcPreOc192FabToFabUCFifoUnFlws_Type()
)
cfcPreOc192FabToFabUCFifoUnFlws.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcPreOc192FabToFabUCFifoUnFlws.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192FabToFabUCFifoUnFlws.setDescription("Count of unicast fifo underflow errors on the ToFabFIA. These errors are caused by the SCA granting without actually getting a request from the ToFabFIA.")
_CfcPreOc192FabToFabMCFifoErrs_Type = Counter32
_CfcPreOc192FabToFabMCFifoErrs_Object = MibTableColumn
cfcPreOc192FabToFabMCFifoErrs = _CfcPreOc192FabToFabMCFifoErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 1, 1, 1, 4),
    _CfcPreOc192FabToFabMCFifoErrs_Type()
)
cfcPreOc192FabToFabMCFifoErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcPreOc192FabToFabMCFifoErrs.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192FabToFabMCFifoErrs.setDescription("Count of multicast fifo overflow and underflow errors on the ToFabFIA. Problems between BMA/CSAR and the ToFabFIA may be one of the reasons for multicast fifo overflow errors. Underflow errors are caused by the SCA granting without actually getting a request from the ToFabFIA.")
_CfcPreOc192FabToFabBmaPEs_Type = Counter32
_CfcPreOc192FabToFabBmaPEs_Object = MibTableColumn
cfcPreOc192FabToFabBmaPEs = _CfcPreOc192FabToFabBmaPEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 1, 1, 1, 5),
    _CfcPreOc192FabToFabBmaPEs_Type()
)
cfcPreOc192FabToFabBmaPEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcPreOc192FabToFabBmaPEs.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192FabToFabBmaPEs.setDescription("Count of parity errors on cells received from BMA by the ToFabFIA.")
_CfcPreOc192FabToFabBmaHskErrs_Type = Counter32
_CfcPreOc192FabToFabBmaHskErrs_Object = MibTableColumn
cfcPreOc192FabToFabBmaHskErrs = _CfcPreOc192FabToFabBmaHskErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 1, 1, 1, 6),
    _CfcPreOc192FabToFabBmaHskErrs_Type()
)
cfcPreOc192FabToFabBmaHskErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcPreOc192FabToFabBmaHskErrs.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192FabToFabBmaHskErrs.setDescription("Count of handshake errors between the BMA/CSAR and the ToFabFIA.")
_CfcPreOc192FabToFabUniDestMCRqs_Type = Counter32
_CfcPreOc192FabToFabUniDestMCRqs_Object = MibTableColumn
cfcPreOc192FabToFabUniDestMCRqs = _CfcPreOc192FabToFabUniDestMCRqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 1, 1, 1, 7),
    _CfcPreOc192FabToFabUniDestMCRqs_Type()
)
cfcPreOc192FabToFabUniDestMCRqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcPreOc192FabToFabUniDestMCRqs.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192FabToFabUniDestMCRqs.setDescription("Count of requests with single destination in a multicast request detected by ToFabFIA. The FIA will send this cell to the destination.")
_CfcPreOc192FabToFabMultiDstUCRqs_Type = Counter32
_CfcPreOc192FabToFabMultiDstUCRqs_Object = MibTableColumn
cfcPreOc192FabToFabMultiDstUCRqs = _CfcPreOc192FabToFabMultiDstUCRqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 1, 1, 1, 8),
    _CfcPreOc192FabToFabMultiDstUCRqs_Type()
)
cfcPreOc192FabToFabMultiDstUCRqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcPreOc192FabToFabMultiDstUCRqs.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192FabToFabMultiDstUCRqs.setDescription("Count of requests with multiple destinations in a unicast request detected by a ToFabFIA. The FIA will drop this cell.")
_CfcPreOc192FabToFabEmptyDestRqs_Type = Counter32
_CfcPreOc192FabToFabEmptyDestRqs_Object = MibTableColumn
cfcPreOc192FabToFabEmptyDestRqs = _CfcPreOc192FabToFabEmptyDestRqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 1, 1, 1, 9),
    _CfcPreOc192FabToFabEmptyDestRqs_Type()
)
cfcPreOc192FabToFabEmptyDestRqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcPreOc192FabToFabEmptyDestRqs.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192FabToFabEmptyDestRqs.setDescription("Count of requests with empty destination detected by ToFabFIA. The FIA will drop this cell.")
_CfcPreOc192FabFrFabTable_Object = MibTable
cfcPreOc192FabFrFabTable = _CfcPreOc192FabFrFabTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 1, 2)
)
if mibBuilder.loadTexts:
    cfcPreOc192FabFrFabTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192FabFrFabTable.setDescription("A table providing pre-OC192 FrFabFIA statistics and information in the managed system.")
_CfcPreOc192FabFrFabEntry_Object = MibTableRow
cfcPreOc192FabFrFabEntry = _CfcPreOc192FabFrFabEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 1, 2, 1)
)
cfcPreOc192FabFrFabEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cfcPreOc192FabFrFabEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192FabFrFabEntry.setDescription("An entry providing various statistics and information of pre-OC192 FrFabFIA on an associated linecard identified by entPhysicalIndex.")
_CfcPreOc192FabFrFabCellFifoPEs_Type = Counter32
_CfcPreOc192FabFrFabCellFifoPEs_Object = MibTableColumn
cfcPreOc192FabFrFabCellFifoPEs = _CfcPreOc192FabFrFabCellFifoPEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 1, 2, 1, 1),
    _CfcPreOc192FabFrFabCellFifoPEs_Type()
)
cfcPreOc192FabFrFabCellFifoPEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcPreOc192FabFrFabCellFifoPEs.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192FabFrFabCellFifoPEs.setDescription("Count of cisco cell fifo parity errors detected by the FrFabFIA while dequeuing cells from the cell fifo.")
_CfcPreOc192FabFrFabRedFifoPEs_Type = Counter32
_CfcPreOc192FabFrFabRedFifoPEs_Object = MibTableColumn
cfcPreOc192FabFrFabRedFifoPEs = _CfcPreOc192FabFrFabRedFifoPEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 1, 2, 1, 2),
    _CfcPreOc192FabFrFabRedFifoPEs_Type()
)
cfcPreOc192FabFrFabRedFifoPEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcPreOc192FabFrFabRedFifoPEs.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192FabFrFabRedFifoPEs.setDescription("Count of redundant data fifo parity errors detected by the FrFabFIA.")
_CfcPreOc192FabFrFabRedFifoOvflws_Type = Counter32
_CfcPreOc192FabFrFabRedFifoOvflws_Object = MibTableColumn
cfcPreOc192FabFrFabRedFifoOvflws = _CfcPreOc192FabFrFabRedFifoOvflws_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 1, 2, 1, 3),
    _CfcPreOc192FabFrFabRedFifoOvflws_Type()
)
cfcPreOc192FabFrFabRedFifoOvflws.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcPreOc192FabFrFabRedFifoOvflws.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192FabFrFabRedFifoOvflws.setDescription("Count of redundant data fifo overflow errors detected by the FrFabFIA. This is caused if the back pressure is broken (i.e. the FrFabFIA exerts back pressure and the SCA keeps giving more data to it).")
_CfcPreOc192FabFrFabCellDrops_Type = Counter32
_CfcPreOc192FabFrFabCellDrops_Object = MibTableColumn
cfcPreOc192FabFrFabCellDrops = _CfcPreOc192FabFrFabCellDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 1, 2, 1, 4),
    _CfcPreOc192FabFrFabCellDrops_Type()
)
cfcPreOc192FabFrFabCellDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcPreOc192FabFrFabCellDrops.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192FabFrFabCellDrops.setDescription("Count of number of cells dropped by the FrFabFIA. In case of non-redundant fabric configuration, cell drops can occur when a parity error is detected on one or more than one serial link. In case of redundant fabric configuration cell drops can occur when a cell gets corrupted on more than one serial link.")
_CfcPreOc192Sca_ObjectIdentity = ObjectIdentity
cfcPreOc192Sca = _CfcPreOc192Sca_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 2)
)
_CfcPreOc192ScaTable_Object = MibTable
cfcPreOc192ScaTable = _CfcPreOc192ScaTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 2, 1)
)
if mibBuilder.loadTexts:
    cfcPreOc192ScaTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192ScaTable.setDescription("A table providing pre-OC192 SCA statistics and information in the managed system.")
_CfcPreOc192ScaEntry_Object = MibTableRow
cfcPreOc192ScaEntry = _CfcPreOc192ScaEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 2, 1, 1)
)
cfcPreOc192ScaEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cfcPreOc192ScaEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192ScaEntry.setDescription("An entry providing various statistics and information of pre-OC192 SCA on an associated CSC identified by entPhysicalIndex.")
_CfcPreOc192ScaReSyncDelay_Type = Unsigned32
_CfcPreOc192ScaReSyncDelay_Object = MibTableColumn
cfcPreOc192ScaReSyncDelay = _CfcPreOc192ScaReSyncDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 2, 1, 1, 1),
    _CfcPreOc192ScaReSyncDelay_Type()
)
cfcPreOc192ScaReSyncDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcPreOc192ScaReSyncDelay.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192ScaReSyncDelay.setDescription("The number of cell periods that the SCA will allow the serial links connected to a module and Xbar to be resynced, if a loss-of-sync has occurred on the corresponding module. The value '0' indicates that on occurrence of LOS, the sca will only log the LOS event and do the scheduling for that module as normal.")
_CfcPreOc192ScaLOSLog_Type = CfcSlotMask
_CfcPreOc192ScaLOSLog_Object = MibTableColumn
cfcPreOc192ScaLOSLog = _CfcPreOc192ScaLOSLog_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 2, 1, 1, 2),
    _CfcPreOc192ScaLOSLog_Type()
)
cfcPreOc192ScaLOSLog.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcPreOc192ScaLOSLog.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192ScaLOSLog.setDescription("Indicates the LOS event occurrence on each linecard connected to this CSC. The corresponding bit is set on occurrence of LOS event on a line card. This object is a read-clear object, that is the value of the object is cleared on every read.")
_CfcPreOc192Xbar_ObjectIdentity = ObjectIdentity
cfcPreOc192Xbar = _CfcPreOc192Xbar_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 3)
)
_CfcPreOc192XbarTable_Object = MibTable
cfcPreOc192XbarTable = _CfcPreOc192XbarTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 3, 1)
)
if mibBuilder.loadTexts:
    cfcPreOc192XbarTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192XbarTable.setDescription("A table providing Pre-OC192 Xbar statistics and information in the managed system.")
_CfcPreOc192XbarEntry_Object = MibTableRow
cfcPreOc192XbarEntry = _CfcPreOc192XbarEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 3, 1, 1)
)
cfcPreOc192XbarEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cfcPreOc192XbarEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192XbarEntry.setDescription("An entry providing various statistics and information of Pre-OC192 Xbar on an associated fabric card identified by entPhysicalIndex.")


class _CfcPreOc192XbarIntrStatus_Type(Bits):
    """Custom type cfcPreOc192XbarIntrStatus based on Bits"""
    namedValues = NamedValues(
        *(("frameLossOfSync", 0),
          ("parityErrorFromSca", 1))
    )

_CfcPreOc192XbarIntrStatus_Type.__name__ = "Bits"
_CfcPreOc192XbarIntrStatus_Object = MibTableColumn
cfcPreOc192XbarIntrStatus = _CfcPreOc192XbarIntrStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 3, 1, 1, 1),
    _CfcPreOc192XbarIntrStatus_Type()
)
cfcPreOc192XbarIntrStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcPreOc192XbarIntrStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192XbarIntrStatus.setDescription("Indicates the occurrence of different alarm conditions in Xbar. This object is a read-clear object, that is the value of the object is cleared on every read.")
_CfcPreOc192XbarParityChkStatus_Type = TruthValue
_CfcPreOc192XbarParityChkStatus_Object = MibTableColumn
cfcPreOc192XbarParityChkStatus = _CfcPreOc192XbarParityChkStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 2, 3, 1, 1, 2),
    _CfcPreOc192XbarParityChkStatus_Type()
)
cfcPreOc192XbarParityChkStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcPreOc192XbarParityChkStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfcPreOc192XbarParityChkStatus.setDescription("Indicates the parity check state in control data received from SCA to the Xbar. true(1) indicates that the parity check is enabled. false(2) indicates that the parity check is disabled.")
_CfcOc192_ObjectIdentity = ObjectIdentity
cfcOc192 = _CfcOc192_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3)
)
_CfcOc192Fab_ObjectIdentity = ObjectIdentity
cfcOc192Fab = _CfcOc192Fab_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1)
)
_CfcOc192FabToFabTable_Object = MibTable
cfcOc192FabToFabTable = _CfcOc192FabToFabTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 1)
)
if mibBuilder.loadTexts:
    cfcOc192FabToFabTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabToFabTable.setDescription("A table providing OC192 ToFabFIA statistics and information in the managed system.")
_CfcOc192FabToFabEntry_Object = MibTableRow
cfcOc192FabToFabEntry = _CfcOc192FabToFabEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 1, 1)
)
cfcOc192FabToFabEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cfcOc192FabToFabEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabToFabEntry.setDescription("An entry providing various statistics and information of OC192 ToFabFIA on an associated linecard identified by entPhysicalIndex.")
_CfcOc192FabToFabMccDataPEs_Type = Counter32
_CfcOc192FabToFabMccDataPEs_Object = MibTableColumn
cfcOc192FabToFabMccDataPEs = _CfcOc192FabToFabMccDataPEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 1, 1, 1),
    _CfcOc192FabToFabMccDataPEs_Type()
)
cfcOc192FabToFabMccDataPEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192FabToFabMccDataPEs.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabToFabMccDataPEs.setDescription("Count of the parity errors on data lines from MCC to ToFabFIA. This error would cause the ToFabFIA to halt.")
_CfcOc192FabToFabMccCmdPEs_Type = Counter32
_CfcOc192FabToFabMccCmdPEs_Object = MibTableColumn
cfcOc192FabToFabMccCmdPEs = _CfcOc192FabToFabMccCmdPEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 1, 1, 2),
    _CfcOc192FabToFabMccCmdPEs_Type()
)
cfcOc192FabToFabMccCmdPEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192FabToFabMccCmdPEs.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabToFabMccCmdPEs.setDescription("Count of the parity errors on command lines from MCC to ToFabFIA. This error would cause the ToFabFIA to halt.")
_CfcOc192FabToFabBackPressurePEs_Type = Counter32
_CfcOc192FabToFabBackPressurePEs_Object = MibTableColumn
cfcOc192FabToFabBackPressurePEs = _CfcOc192FabToFabBackPressurePEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 1, 1, 3),
    _CfcOc192FabToFabBackPressurePEs_Type()
)
cfcOc192FabToFabBackPressurePEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192FabToFabBackPressurePEs.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabToFabBackPressurePEs.setDescription("Count of the parity errors on back pressure line from FrFabFIA to ToFabFIA. This error would cause the ToFabFIA to halt.")
_CfcOc192FabToFabCellFifoOvFlws_Type = Counter32
_CfcOc192FabToFabCellFifoOvFlws_Object = MibTableColumn
cfcOc192FabToFabCellFifoOvFlws = _CfcOc192FabToFabCellFifoOvFlws_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 1, 1, 4),
    _CfcOc192FabToFabCellFifoOvFlws_Type()
)
cfcOc192FabToFabCellFifoOvFlws.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192FabToFabCellFifoOvFlws.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabToFabCellFifoOvFlws.setDescription("Count of the cell fifo overflow errors detected by the ToFabFIA. This error would cause the ToFabFIA to halt.")
_CfcOc192FabToFabCellFifoUnFlws_Type = Counter32
_CfcOc192FabToFabCellFifoUnFlws_Object = MibTableColumn
cfcOc192FabToFabCellFifoUnFlws = _CfcOc192FabToFabCellFifoUnFlws_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 1, 1, 5),
    _CfcOc192FabToFabCellFifoUnFlws_Type()
)
cfcOc192FabToFabCellFifoUnFlws.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192FabToFabCellFifoUnFlws.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabToFabCellFifoUnFlws.setDescription("Count of the cell fifo underflow errors detected by the ToFabFIA. This error would cause the ToFabFIA to halt.")
_CfcOc192FabToFabMccCmdSeqEndErrs_Type = Counter32
_CfcOc192FabToFabMccCmdSeqEndErrs_Object = MibTableColumn
cfcOc192FabToFabMccCmdSeqEndErrs = _CfcOc192FabToFabMccCmdSeqEndErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 1, 1, 6),
    _CfcOc192FabToFabMccCmdSeqEndErrs_Type()
)
cfcOc192FabToFabMccCmdSeqEndErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192FabToFabMccCmdSeqEndErrs.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabToFabMccCmdSeqEndErrs.setDescription("Count of the illegal sequence of command errors where a middle or start command followed by a start command is received from MCC.")
_CfcOc192FabToFabMccCmdSeqStrErrs_Type = Counter32
_CfcOc192FabToFabMccCmdSeqStrErrs_Object = MibTableColumn
cfcOc192FabToFabMccCmdSeqStrErrs = _CfcOc192FabToFabMccCmdSeqStrErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 1, 1, 7),
    _CfcOc192FabToFabMccCmdSeqStrErrs_Type()
)
cfcOc192FabToFabMccCmdSeqStrErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192FabToFabMccCmdSeqStrErrs.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabToFabMccCmdSeqStrErrs.setDescription("Count of the illegal sequence of command errors where an end command followed by an end or middle command is received from MCC.")
_CfcOc192FabFrFabTable_Object = MibTable
cfcOc192FabFrFabTable = _CfcOc192FabFrFabTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 2)
)
if mibBuilder.loadTexts:
    cfcOc192FabFrFabTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabTable.setDescription("A table providing FrFabFIA statistics and information in the managed system.")
_CfcOc192FabFrFabEntry_Object = MibTableRow
cfcOc192FabFrFabEntry = _CfcOc192FabFrFabEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 2, 1)
)
cfcOc192FabFrFabEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cfcOc192FabFrFabEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabEntry.setDescription("An entry providing various statistics and information of OC192 FrFabFIA on an associated linecard identified by entPhysicalIndex.")
_CfcOc192FabFrFabPktLenErrs_Type = Counter32
_CfcOc192FabFrFabPktLenErrs_Object = MibTableColumn
cfcOc192FabFrFabPktLenErrs = _CfcOc192FabFrFabPktLenErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 2, 1, 1),
    _CfcOc192FabFrFabPktLenErrs_Type()
)
cfcOc192FabFrFabPktLenErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabPktLenErrs.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabPktLenErrs.setDescription("Count of the packets (after reassembly from Cisco cells) which exceed the maximum permitted packet length of FrFabFIA. These packets will be dropped.")
_CfcOc192FabFrFabExtRamPEs_Type = Counter32
_CfcOc192FabFrFabExtRamPEs_Object = MibTableColumn
cfcOc192FabFrFabExtRamPEs = _CfcOc192FabFrFabExtRamPEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 2, 1, 2),
    _CfcOc192FabFrFabExtRamPEs_Type()
)
cfcOc192FabFrFabExtRamPEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabExtRamPEs.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabExtRamPEs.setDescription("Count of the parity errors detected in FrFabFIA's external SRAM.")
_CfcOc192FabFrFabPktLenPEs_Type = Counter32
_CfcOc192FabFrFabPktLenPEs_Object = MibTableColumn
cfcOc192FabFrFabPktLenPEs = _CfcOc192FabFrFabPktLenPEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 2, 1, 3),
    _CfcOc192FabFrFabPktLenPEs_Type()
)
cfcOc192FabFrFabPktLenPEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabPktLenPEs.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabPktLenPEs.setDescription("Count of the parity errors detected in payload packet length field of the FrFabFIA's Payload Header SRAM.")
_CfcOc192FabFrFabHdrSramPEs_Type = Counter32
_CfcOc192FabFrFabHdrSramPEs_Object = MibTableColumn
cfcOc192FabFrFabHdrSramPEs = _CfcOc192FabFrFabHdrSramPEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 2, 1, 4),
    _CfcOc192FabFrFabHdrSramPEs_Type()
)
cfcOc192FabFrFabHdrSramPEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabHdrSramPEs.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabHdrSramPEs.setDescription("Count of the parity errors detected in payload header field of the FrFabFIA's Payload Header SRAM.")
_CfcOc192FabFrFabTxCtrlPEs_Type = Counter32
_CfcOc192FabFrFabTxCtrlPEs_Object = MibTableColumn
cfcOc192FabFrFabTxCtrlPEs = _CfcOc192FabFrFabTxCtrlPEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 2, 1, 5),
    _CfcOc192FabFrFabTxCtrlPEs_Type()
)
cfcOc192FabFrFabTxCtrlPEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabTxCtrlPEs.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabTxCtrlPEs.setDescription("Count of the parity errors detected on the Tx control bits of FrFabFIA.")
_CfcOc192FabFrFabHdrFifoOvFlws_Type = Counter32
_CfcOc192FabFrFabHdrFifoOvFlws_Object = MibTableColumn
cfcOc192FabFrFabHdrFifoOvFlws = _CfcOc192FabFrFabHdrFifoOvFlws_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 2, 1, 6),
    _CfcOc192FabFrFabHdrFifoOvFlws_Type()
)
cfcOc192FabFrFabHdrFifoOvFlws.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabHdrFifoOvFlws.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabHdrFifoOvFlws.setDescription("Count of the overflow errors in the FrFabFIA's reassembly fifos in the on-chip payload header SRAM.")
_CfcOc192FabFrFabExtSramOvFlws_Type = Counter32
_CfcOc192FabFrFabExtSramOvFlws_Object = MibTableColumn
cfcOc192FabFrFabExtSramOvFlws = _CfcOc192FabFrFabExtSramOvFlws_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 2, 1, 7),
    _CfcOc192FabFrFabExtSramOvFlws_Type()
)
cfcOc192FabFrFabExtSramOvFlws.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabExtSramOvFlws.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabExtSramOvFlws.setDescription("Count of the overflow errors in the FrFabFIA's reassembly external SRAM's payload fifos.")
_CfcOc192FabFrFabFirstLastErrs_Type = Counter32
_CfcOc192FabFrFabFirstLastErrs_Object = MibTableColumn
cfcOc192FabFrFabFirstLastErrs = _CfcOc192FabFrFabFirstLastErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 2, 1, 8),
    _CfcOc192FabFrFabFirstLastErrs_Type()
)
cfcOc192FabFrFabFirstLastErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabFirstLastErrs.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabFirstLastErrs.setDescription("Count of the First-Last errors detected by FrFabFIA's. If a first cell is received for a reassembly fifo, while an earlier packet in the same reassembly fifo is still waiting for its last cell, then it is called a First-Last Error.")
_CfcOc192FabFrFabSeqErrs_Type = Counter32
_CfcOc192FabFrFabSeqErrs_Object = MibTableColumn
cfcOc192FabFrFabSeqErrs = _CfcOc192FabFrFabSeqErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 2, 1, 9),
    _CfcOc192FabFrFabSeqErrs_Type()
)
cfcOc192FabFrFabSeqErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabSeqErrs.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabSeqErrs.setDescription("Count of the sequence errors detected by FrFabFIA in the cells received for reassembly. If a cell is received whose sequence number is not an unit increment from the previous cell of the same packet then it is a sequence error.")
_CfcOc192FabFrFabSliTable_Object = MibTable
cfcOc192FabFrFabSliTable = _CfcOc192FabFrFabSliTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 3)
)
if mibBuilder.loadTexts:
    cfcOc192FabFrFabSliTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabSliTable.setDescription("A table providing per serial link information maintained by the OC192 FrFabFIA in the managed system.")
_CfcOc192FabFrFabSliEntry_Object = MibTableRow
cfcOc192FabFrFabSliEntry = _CfcOc192FabFrFabSliEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 3, 1)
)
cfcOc192FabFrFabSliEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-FABRIC-C12K-MIB", "cfcOc192FabFrFabSliSwitchIndex"),
)
if mibBuilder.loadTexts:
    cfcOc192FabFrFabSliEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabSliEntry.setDescription("An entry providing per serial link information maintained by the OC192 FrFabFIA on an associated linecard identified by entPhysicalIndex.")
_CfcOc192FabFrFabSliSwitchIndex_Type = PhysicalIndex
_CfcOc192FabFrFabSliSwitchIndex_Object = MibTableColumn
cfcOc192FabFrFabSliSwitchIndex = _CfcOc192FabFrFabSliSwitchIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 3, 1, 1),
    _CfcOc192FabFrFabSliSwitchIndex_Type()
)
cfcOc192FabFrFabSliSwitchIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabSliSwitchIndex.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabSliSwitchIndex.setDescription("The entPhysicalIndex of the switch fabric cards (CSC/SFC) present in the monitored system.")
_CfcOc192FabFrFabSliXorErrs_Type = Counter32
_CfcOc192FabFrFabSliXorErrs_Object = MibTableColumn
cfcOc192FabFrFabSliXorErrs = _CfcOc192FabFrFabSliXorErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 3, 1, 2),
    _CfcOc192FabFrFabSliXorErrs_Type()
)
cfcOc192FabFrFabSliXorErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabSliXorErrs.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabSliXorErrs.setDescription("Count of the XOR check errors detected by FrFabFIA reassembly. The data paths are horizontally XORed and the result is expected to match the contents of the redundant path else it is counted as XOR error, this error applies only in redundant mode of fabric.")
_CfcOc192FabFrFabSliCellDrops_Type = Counter32
_CfcOc192FabFrFabSliCellDrops_Object = MibTableColumn
cfcOc192FabFrFabSliCellDrops = _CfcOc192FabFrFabSliCellDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 3, 1, 3),
    _CfcOc192FabFrFabSliCellDrops_Type()
)
cfcOc192FabFrFabSliCellDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabSliCellDrops.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabSliCellDrops.setDescription("Count of the total cells dropped by the FrFabFIA from the fabric card due to uncorrectable errors. Uncorrectable errors are the errors other than CRC, LOS, Horizontal XOR and idle cell which cannot be corrected.")
_CfcOc192FabFrFabStatTable_Object = MibTable
cfcOc192FabFrFabStatTable = _CfcOc192FabFrFabStatTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 4)
)
if mibBuilder.loadTexts:
    cfcOc192FabFrFabStatTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabStatTable.setDescription("A table providing per module statistics information maintained by the OC192 FrFabFIA in the managed system.")
_CfcOc192FabFrFabStatEntry_Object = MibTableRow
cfcOc192FabFrFabStatEntry = _CfcOc192FabFrFabStatEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 4, 1)
)
cfcOc192FabFrFabStatEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-FABRIC-C12K-MIB", "cfcOc192FabFrFabStatLCIndex"),
)
if mibBuilder.loadTexts:
    cfcOc192FabFrFabStatEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabStatEntry.setDescription("An entry providing per module statistics information maintained by the OC192 FrFabFIA on an associated linecard identified by entPhysicalIndex.")
_CfcOc192FabFrFabStatLCIndex_Type = PhysicalIndex
_CfcOc192FabFrFabStatLCIndex_Object = MibTableColumn
cfcOc192FabFrFabStatLCIndex = _CfcOc192FabFrFabStatLCIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 4, 1, 1),
    _CfcOc192FabFrFabStatLCIndex_Type()
)
cfcOc192FabFrFabStatLCIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabStatLCIndex.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabStatLCIndex.setDescription("The entPhysicalIndex of the Line card present in the monitored system.")
_CfcOc192FabFrFabStatUCHiPktDrops_Type = Counter32
_CfcOc192FabFrFabStatUCHiPktDrops_Object = MibTableColumn
cfcOc192FabFrFabStatUCHiPktDrops = _CfcOc192FabFrFabStatUCHiPktDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 4, 1, 2),
    _CfcOc192FabFrFabStatUCHiPktDrops_Type()
)
cfcOc192FabFrFabStatUCHiPktDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabStatUCHiPktDrops.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabStatUCHiPktDrops.setDescription("Count of Unicast high priority packets dropped, from source module indicated by cfcOc192FabFrFabStatLCIndex.")
_CfcOc192FabFrFabStatUCLoPktDrops_Type = Counter32
_CfcOc192FabFrFabStatUCLoPktDrops_Object = MibTableColumn
cfcOc192FabFrFabStatUCLoPktDrops = _CfcOc192FabFrFabStatUCLoPktDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 4, 1, 3),
    _CfcOc192FabFrFabStatUCLoPktDrops_Type()
)
cfcOc192FabFrFabStatUCLoPktDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabStatUCLoPktDrops.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabStatUCLoPktDrops.setDescription("Count of Unicast low priority packets dropped, from source module indicated by cfcOc192FabFrFabStatLCIndex.")
_CfcOc192FabFrFabStatMCHiPktDrops_Type = Counter32
_CfcOc192FabFrFabStatMCHiPktDrops_Object = MibTableColumn
cfcOc192FabFrFabStatMCHiPktDrops = _CfcOc192FabFrFabStatMCHiPktDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 4, 1, 4),
    _CfcOc192FabFrFabStatMCHiPktDrops_Type()
)
cfcOc192FabFrFabStatMCHiPktDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabStatMCHiPktDrops.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabStatMCHiPktDrops.setDescription("Count of Multicast high priority packets dropped, from source module indicated by cfcOc192FabFrFabStatLCIndex.")
_CfcOc192FabFrFabStatMCLoPktDrops_Type = Counter32
_CfcOc192FabFrFabStatMCLoPktDrops_Object = MibTableColumn
cfcOc192FabFrFabStatMCLoPktDrops = _CfcOc192FabFrFabStatMCLoPktDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 1, 4, 1, 5),
    _CfcOc192FabFrFabStatMCLoPktDrops_Type()
)
cfcOc192FabFrFabStatMCLoPktDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabStatMCLoPktDrops.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192FabFrFabStatMCLoPktDrops.setDescription("Count of Multicast low priority packets dropped, from source module indicated by cfcOc192FabFrFabStatLCIndex.")
_CfcOc192Sca_ObjectIdentity = ObjectIdentity
cfcOc192Sca = _CfcOc192Sca_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 2)
)
_CfcOc192ScaTable_Object = MibTable
cfcOc192ScaTable = _CfcOc192ScaTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 2, 1)
)
if mibBuilder.loadTexts:
    cfcOc192ScaTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192ScaTable.setDescription("A table providing OC192 SCA statistics and information in the managed system.")
_CfcOc192ScaEntry_Object = MibTableRow
cfcOc192ScaEntry = _CfcOc192ScaEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 2, 1, 1)
)
cfcOc192ScaEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cfcOc192ScaEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192ScaEntry.setDescription("An entry providing various statistics and information of OC192 SCA on an associated CSC identified by entPhysicalIndex.")
_CfcOc192ScaRotationPeriod_Type = Unsigned32
_CfcOc192ScaRotationPeriod_Object = MibTableColumn
cfcOc192ScaRotationPeriod = _CfcOc192ScaRotationPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 2, 1, 1, 1),
    _CfcOc192ScaRotationPeriod_Type()
)
cfcOc192ScaRotationPeriod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192ScaRotationPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192ScaRotationPeriod.setDescription("Determines the period of rotating the priority between Unicast and Multicast, in cell periods, when the SCA is configured with alternating priority mode. For example, if the value of this object is 63 then the priority will change every 64 cell periods, if the value is 0 then the priority will change every cell period.")
_CfcOc192ScaDisableGrants_Type = CfcSlotMask
_CfcOc192ScaDisableGrants_Object = MibTableColumn
cfcOc192ScaDisableGrants = _CfcOc192ScaDisableGrants_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 2, 1, 1, 2),
    _CfcOc192ScaDisableGrants_Type()
)
cfcOc192ScaDisableGrants.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192ScaDisableGrants.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192ScaDisableGrants.setDescription("Indicates the disable of grants by SCA to any requests coming from a specific module. The corresponding bit is set for each module.")
_CfcOc192Xbar_ObjectIdentity = ObjectIdentity
cfcOc192Xbar = _CfcOc192Xbar_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 3)
)
_CfcOc192XbarTable_Object = MibTable
cfcOc192XbarTable = _CfcOc192XbarTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 3, 1)
)
if mibBuilder.loadTexts:
    cfcOc192XbarTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192XbarTable.setDescription("A table providing OC192 Xbar statistics and information in the managed system.")
_CfcOc192XbarEntry_Object = MibTableRow
cfcOc192XbarEntry = _CfcOc192XbarEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 3, 1, 1)
)
cfcOc192XbarEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cfcOc192XbarEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192XbarEntry.setDescription("An entry providing various statistics and information of OC192 Xbar on an associated fabric card identified by entPhysicalIndex.")


class _CfcOc192XbarCtrlLOSStatus_Type(Bits):
    """Custom type cfcOc192XbarCtrlLOSStatus based on Bits"""
    namedValues = NamedValues(
        *(("frameLosErr", 0),
          ("sliErrorOnControlLink0", 1),
          ("sliErrorOnControlLink1", 2),
          ("sliErrorOnControlLink2", 3),
          ("sliErrorOnControlLink3", 4))
    )

_CfcOc192XbarCtrlLOSStatus_Type.__name__ = "Bits"
_CfcOc192XbarCtrlLOSStatus_Object = MibTableColumn
cfcOc192XbarCtrlLOSStatus = _CfcOc192XbarCtrlLOSStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 3, 1, 1, 1),
    _CfcOc192XbarCtrlLOSStatus_Type()
)
cfcOc192XbarCtrlLOSStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192XbarCtrlLOSStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192XbarCtrlLOSStatus.setDescription("Indicates the occurrence of LOS errors on the control path of Xbar. frameLosErr (0) -- Frame LOS error. sliErrorOnControlLink0 (1) -- LOS detected on SLI control link 0. sliErrorOnControlLink1 (2) -- LOS detected on SLI control link 1. sliErrorOnControlLink2 (3) -- LOS detected on SLI control link 2. sliErrorOnControlLink3 (4) -- LOS detected on SLI control link 3. This object is a read-clear object, that is the value of the object is cleared on every read.")


class _CfcOc192XbarCtrlCRCErr_Type(Bits):
    """Custom type cfcOc192XbarCtrlCRCErr based on Bits"""
    namedValues = NamedValues(
        *(("ctlCrcErrorLink0", 0),
          ("ctlCrcErrorLink1", 1),
          ("ctlCrcErrorLink2", 2),
          ("ctlCrcErrorLink3", 3))
    )

_CfcOc192XbarCtrlCRCErr_Type.__name__ = "Bits"
_CfcOc192XbarCtrlCRCErr_Object = MibTableColumn
cfcOc192XbarCtrlCRCErr = _CfcOc192XbarCtrlCRCErr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 3, 3, 1, 1, 2),
    _CfcOc192XbarCtrlCRCErr_Type()
)
cfcOc192XbarCtrlCRCErr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcOc192XbarCtrlCRCErr.setStatus("current")
if mibBuilder.loadTexts:
    cfcOc192XbarCtrlCRCErr.setDescription("Indicates the occurrence of CRC error on any of the four control links. This object is a read-clear object, that is the value of the object is cleared on every read.")
_CfcNotif_ObjectIdentity = ObjectIdentity
cfcNotif = _CfcNotif_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 4)
)


class _CfcNotifEnable_Type(TruthValue):
    """Custom type cfcNotifEnable based on TruthValue"""
    defaultValue = 2


_CfcNotifEnable_Type.__name__ = "TruthValue"
_CfcNotifEnable_Object = MibScalar
cfcNotifEnable = _CfcNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 1, 4, 1),
    _CfcNotifEnable_Type()
)
cfcNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfcNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cfcNotifEnable.setDescription("This variable indicates whether the system produces the notifications defined in the MIB. A false value will prevent the notifications in the MIB from being generated by the system.")
_CiscoFabricC12kMIBConform_ObjectIdentity = ObjectIdentity
ciscoFabricC12kMIBConform = _CiscoFabricC12kMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 2)
)
_CiscoFabricC12kMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoFabricC12kMIBCompliances = _CiscoFabricC12kMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 2, 1)
)
_CiscoFabricC12kMIBGroups_ObjectIdentity = ObjectIdentity
ciscoFabricC12kMIBGroups = _CiscoFabricC12kMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 2, 2)
)

# Managed Objects groups

ciscoFabricC12kGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 2, 2, 1)
)
ciscoFabricC12kGlobalGroup.setObjects(
      *(("CISCO-FABRIC-C12K-MIB", "cfcGenericGlobalFabConfigMode"),
        ("CISCO-FABRIC-C12K-MIB", "cfcGenericGlobalFabMasterSched"))
)
if mibBuilder.loadTexts:
    ciscoFabricC12kGlobalGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFabricC12kGlobalGroup.setDescription("A collection of Global fabric configuration objects.")

ciscoFabricC12kFiaGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 2, 2, 2)
)
ciscoFabricC12kFiaGroup.setObjects(
      *(("CISCO-FABRIC-C12K-MIB", "cfcGenericFabToFabState"),
        ("CISCO-FABRIC-C12K-MIB", "cfcGenericFabToFabGrantPEs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcGenericFabToFabRequestPEs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcGenericFabToFabCellFifoPEs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcGenericFabFrFabState"),
        ("CISCO-FABRIC-C12K-MIB", "cfcGenericFabFrFabSliLOSErrors"),
        ("CISCO-FABRIC-C12K-MIB", "cfcGenericFabFrFabSliCRCErrors"),
        ("CISCO-FABRIC-C12K-MIB", "cfcGenericFabFrFabSliLOSState"))
)
if mibBuilder.loadTexts:
    ciscoFabricC12kFiaGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFabricC12kFiaGroup.setDescription("A collection of generic FIA status and statistics objects.")

ciscoFabricC12kScaGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 2, 2, 3)
)
ciscoFabricC12kScaGroup.setObjects(
      *(("CISCO-FABRIC-C12K-MIB", "cfcGenericScaIdentifier"),
        ("CISCO-FABRIC-C12K-MIB", "cfcGenericScaIntrStatus"),
        ("CISCO-FABRIC-C12K-MIB", "cfcGenericScaIntrsEnabled"),
        ("CISCO-FABRIC-C12K-MIB", "cfcGenericScaConfig"),
        ("CISCO-FABRIC-C12K-MIB", "cfcGenericScaPELog"),
        ("CISCO-FABRIC-C12K-MIB", "cfcGenericScaFifoOverflowLog"),
        ("CISCO-FABRIC-C12K-MIB", "cfcGenericScaLCsEnabled"),
        ("CISCO-FABRIC-C12K-MIB", "cfcGenericScaForcedBackPressure"),
        ("CISCO-FABRIC-C12K-MIB", "cfcGenericScaPreOc192LCsPresent"))
)
if mibBuilder.loadTexts:
    ciscoFabricC12kScaGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFabricC12kScaGroup.setDescription("A collection of generic SCA status objects.")

ciscoFabricC12kXbarGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 2, 2, 4)
)
ciscoFabricC12kXbarGroup.setObjects(
    ("CISCO-FABRIC-C12K-MIB", "cfcGenericXbarIdentifier")
)
if mibBuilder.loadTexts:
    ciscoFabricC12kXbarGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFabricC12kXbarGroup.setDescription("A collection of generic Xbar status objects.")

ciscoFabricC12kPreOc192FiaGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 2, 2, 5)
)
ciscoFabricC12kPreOc192FiaGroup.setObjects(
      *(("CISCO-FABRIC-C12K-MIB", "cfcPreOc192FabToFabScaLosts"),
        ("CISCO-FABRIC-C12K-MIB", "cfcPreOc192FabToFabUCFifoOvFlws"),
        ("CISCO-FABRIC-C12K-MIB", "cfcPreOc192FabToFabUCFifoUnFlws"),
        ("CISCO-FABRIC-C12K-MIB", "cfcPreOc192FabToFabMCFifoErrs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcPreOc192FabToFabBmaPEs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcPreOc192FabToFabBmaHskErrs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcPreOc192FabToFabUniDestMCRqs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcPreOc192FabToFabMultiDstUCRqs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcPreOc192FabToFabEmptyDestRqs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcPreOc192FabFrFabCellFifoPEs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcPreOc192FabFrFabRedFifoPEs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcPreOc192FabFrFabRedFifoOvflws"),
        ("CISCO-FABRIC-C12K-MIB", "cfcPreOc192FabFrFabCellDrops"))
)
if mibBuilder.loadTexts:
    ciscoFabricC12kPreOc192FiaGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFabricC12kPreOc192FiaGroup.setDescription("A collection of pre-OC192 FIA status and statistics objects.")

ciscoFabricC12kPreOc192ScaGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 2, 2, 6)
)
ciscoFabricC12kPreOc192ScaGroup.setObjects(
      *(("CISCO-FABRIC-C12K-MIB", "cfcPreOc192ScaReSyncDelay"),
        ("CISCO-FABRIC-C12K-MIB", "cfcPreOc192ScaLOSLog"))
)
if mibBuilder.loadTexts:
    ciscoFabricC12kPreOc192ScaGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFabricC12kPreOc192ScaGroup.setDescription("A collection of Pre-OC192 SCA status objects.")

ciscoFabricC12kPreOc192XbarGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 2, 2, 7)
)
ciscoFabricC12kPreOc192XbarGroup.setObjects(
      *(("CISCO-FABRIC-C12K-MIB", "cfcPreOc192XbarIntrStatus"),
        ("CISCO-FABRIC-C12K-MIB", "cfcPreOc192XbarParityChkStatus"))
)
if mibBuilder.loadTexts:
    ciscoFabricC12kPreOc192XbarGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFabricC12kPreOc192XbarGroup.setDescription("A collection of Pre-Oc192 Xbar status objects.")

ciscoFabricC12kOc192FiaGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 2, 2, 8)
)
ciscoFabricC12kOc192FiaGroup.setObjects(
      *(("CISCO-FABRIC-C12K-MIB", "cfcOc192FabToFabMccDataPEs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192FabToFabMccCmdPEs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192FabToFabBackPressurePEs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192FabToFabCellFifoOvFlws"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192FabToFabCellFifoUnFlws"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192FabToFabMccCmdSeqEndErrs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192FabToFabMccCmdSeqStrErrs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192FabFrFabPktLenErrs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192FabFrFabExtRamPEs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192FabFrFabPktLenPEs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192FabFrFabHdrSramPEs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192FabFrFabTxCtrlPEs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192FabFrFabHdrFifoOvFlws"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192FabFrFabExtSramOvFlws"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192FabFrFabFirstLastErrs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192FabFrFabSeqErrs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192FabFrFabSliXorErrs"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192FabFrFabSliCellDrops"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192FabFrFabStatUCHiPktDrops"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192FabFrFabStatUCLoPktDrops"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192FabFrFabStatMCHiPktDrops"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192FabFrFabStatMCLoPktDrops"))
)
if mibBuilder.loadTexts:
    ciscoFabricC12kOc192FiaGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFabricC12kOc192FiaGroup.setDescription("A collection of OC192 FIA status and statistics objects.")

ciscoFabricC12kOc192LCGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 2, 2, 9)
)
ciscoFabricC12kOc192LCGroup.setObjects(
    ("CISCO-FABRIC-C12K-MIB", "cfcGenericScaOc192LCsPresent")
)
if mibBuilder.loadTexts:
    ciscoFabricC12kOc192LCGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFabricC12kOc192LCGroup.setDescription("A collection of OC192 linecard generic objects.")

ciscoFabricC12kOc192ScaGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 2, 2, 10)
)
ciscoFabricC12kOc192ScaGroup.setObjects(
      *(("CISCO-FABRIC-C12K-MIB", "cfcOc192ScaRotationPeriod"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192ScaDisableGrants"))
)
if mibBuilder.loadTexts:
    ciscoFabricC12kOc192ScaGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFabricC12kOc192ScaGroup.setDescription("A collection of OC192 SCA status objects.")

ciscoFabricC12kOc192XbarGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 2, 2, 11)
)
ciscoFabricC12kOc192XbarGroup.setObjects(
      *(("CISCO-FABRIC-C12K-MIB", "cfcOc192XbarCtrlLOSStatus"),
        ("CISCO-FABRIC-C12K-MIB", "cfcOc192XbarCtrlCRCErr"))
)
if mibBuilder.loadTexts:
    ciscoFabricC12kOc192XbarGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFabricC12kOc192XbarGroup.setDescription("A collection of OC192 Xbar status objects.")

ciscoFabricC12kNotifEnableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 2, 2, 12)
)
ciscoFabricC12kNotifEnableGroup.setObjects(
    ("CISCO-FABRIC-C12K-MIB", "cfcNotifEnable")
)
if mibBuilder.loadTexts:
    ciscoFabricC12kNotifEnableGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFabricC12kNotifEnableGroup.setDescription("The collection of objects which are used to control generation of notification.")


# Notification objects

ciscoFabricC12kMIBFabMasterSchCh = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 0, 1)
)
ciscoFabricC12kMIBFabMasterSchCh.setObjects(
      *(("CISCO-FABRIC-C12K-MIB", "cfcGenericGlobalFabMasterSched"),
        ("ENTITY-MIB", "entPhysicalName"))
)
if mibBuilder.loadTexts:
    ciscoFabricC12kMIBFabMasterSchCh.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFabricC12kMIBFabMasterSchCh.setDescription("This notification is generated when master scheduler on the system changes. It typically indicates the switchover of the scheduler card. cfcGenericGlobalFabMasterSched represents the entPhysicalIndex of the new master scheduler card, while entPhysicalName represents the entity physical name of the card. The case of all scheduler cards going down would be represented by a value 0 for the cfcGenericGlobalFabMasterSched and noSuchInstance for the entPhysicalName.")


# Notifications groups

ciscoFabricC12kNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 2, 2, 13)
)
ciscoFabricC12kNotifGroup.setObjects(
    ("CISCO-FABRIC-C12K-MIB", "ciscoFabricC12kMIBFabMasterSchCh")
)
if mibBuilder.loadTexts:
    ciscoFabricC12kNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFabricC12kNotifGroup.setDescription("A collection of notifications generated by the devices supporting this MIB.")


# Agent capabilities


# Module compliance

ciscoFabricC12kMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 281, 2, 1, 1)
)
ciscoFabricC12kMIBCompliance.setObjects(
      *(("CISCO-FABRIC-C12K-MIB", "ciscoFabricC12kGlobalGroup"),
        ("CISCO-FABRIC-C12K-MIB", "ciscoFabricC12kFiaGroup"),
        ("CISCO-FABRIC-C12K-MIB", "ciscoFabricC12kScaGroup"),
        ("CISCO-FABRIC-C12K-MIB", "ciscoFabricC12kXbarGroup"),
        ("CISCO-FABRIC-C12K-MIB", "ciscoFabricC12kPreOc192FiaGroup"),
        ("CISCO-FABRIC-C12K-MIB", "ciscoFabricC12kNotifEnableGroup"),
        ("CISCO-FABRIC-C12K-MIB", "ciscoFabricC12kNotifGroup"),
        ("CISCO-FABRIC-C12K-MIB", "ciscoFabricC12kPreOc192ScaGroup"),
        ("CISCO-FABRIC-C12K-MIB", "ciscoFabricC12kPreOc192XbarGroup"),
        ("CISCO-FABRIC-C12K-MIB", "ciscoFabricC12kOc192FiaGroup"),
        ("CISCO-FABRIC-C12K-MIB", "ciscoFabricC12kOc192LCGroup"),
        ("CISCO-FABRIC-C12K-MIB", "ciscoFabricC12kOc192ScaGroup"),
        ("CISCO-FABRIC-C12K-MIB", "ciscoFabricC12kOc192XbarGroup"))
)
if mibBuilder.loadTexts:
    ciscoFabricC12kMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFabricC12kMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-FABRIC-C12K-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FABRIC-C12K-MIB",
    **{"CfcFabricConfigMode": CfcFabricConfigMode,
       "CfcFabricFiaState": CfcFabricFiaState,
       "CfcScaInterrupts": CfcScaInterrupts,
       "CfcSlotMask": CfcSlotMask,
       "ciscoFabricC12kMIB": ciscoFabricC12kMIB,
       "ciscoFabricC12kMIBNotifs": ciscoFabricC12kMIBNotifs,
       "ciscoFabricC12kMIBFabMasterSchCh": ciscoFabricC12kMIBFabMasterSchCh,
       "ciscoFabricC12kMIBObjects": ciscoFabricC12kMIBObjects,
       "cfcGeneric": cfcGeneric,
       "cfcGenericGlobal": cfcGenericGlobal,
       "cfcGenericGlobalFabConfigMode": cfcGenericGlobalFabConfigMode,
       "cfcGenericGlobalFabMasterSched": cfcGenericGlobalFabMasterSched,
       "cfcGenericFab": cfcGenericFab,
       "cfcGenericFabToFabTable": cfcGenericFabToFabTable,
       "cfcGenericFabToFabEntry": cfcGenericFabToFabEntry,
       "cfcGenericFabToFabState": cfcGenericFabToFabState,
       "cfcGenericFabToFabGrantPEs": cfcGenericFabToFabGrantPEs,
       "cfcGenericFabToFabRequestPEs": cfcGenericFabToFabRequestPEs,
       "cfcGenericFabToFabCellFifoPEs": cfcGenericFabToFabCellFifoPEs,
       "cfcGenericFabFrFabTable": cfcGenericFabFrFabTable,
       "cfcGenericFabFrFabEntry": cfcGenericFabFrFabEntry,
       "cfcGenericFabFrFabState": cfcGenericFabFrFabState,
       "cfcGenericFabFrFabSliTable": cfcGenericFabFrFabSliTable,
       "cfcGenericFabFrFabSliEntry": cfcGenericFabFrFabSliEntry,
       "cfcGenericFabFrFabSliFabIndex": cfcGenericFabFrFabSliFabIndex,
       "cfcGenericFabFrFabSliLOSErrors": cfcGenericFabFrFabSliLOSErrors,
       "cfcGenericFabFrFabSliCRCErrors": cfcGenericFabFrFabSliCRCErrors,
       "cfcGenericFabFrFabSliLOSState": cfcGenericFabFrFabSliLOSState,
       "cfcGenericSca": cfcGenericSca,
       "cfcGenericScaTable": cfcGenericScaTable,
       "cfcGenericScaEntry": cfcGenericScaEntry,
       "cfcGenericScaIdentifier": cfcGenericScaIdentifier,
       "cfcGenericScaIntrStatus": cfcGenericScaIntrStatus,
       "cfcGenericScaIntrsEnabled": cfcGenericScaIntrsEnabled,
       "cfcGenericScaConfig": cfcGenericScaConfig,
       "cfcGenericScaPELog": cfcGenericScaPELog,
       "cfcGenericScaFifoOverflowLog": cfcGenericScaFifoOverflowLog,
       "cfcGenericScaLCsEnabled": cfcGenericScaLCsEnabled,
       "cfcGenericScaForcedBackPressure": cfcGenericScaForcedBackPressure,
       "cfcGenericScaOc192LCsPresent": cfcGenericScaOc192LCsPresent,
       "cfcGenericScaPreOc192LCsPresent": cfcGenericScaPreOc192LCsPresent,
       "cfcGenericXbar": cfcGenericXbar,
       "cfcGenericXbarTable": cfcGenericXbarTable,
       "cfcGenericXbarEntry": cfcGenericXbarEntry,
       "cfcGenericXbarIdentifier": cfcGenericXbarIdentifier,
       "cfcPreOc192": cfcPreOc192,
       "cfcPreOc192Fab": cfcPreOc192Fab,
       "cfcPreOc192FabToFabTable": cfcPreOc192FabToFabTable,
       "cfcPreOc192FabToFabEntry": cfcPreOc192FabToFabEntry,
       "cfcPreOc192FabToFabScaLosts": cfcPreOc192FabToFabScaLosts,
       "cfcPreOc192FabToFabUCFifoOvFlws": cfcPreOc192FabToFabUCFifoOvFlws,
       "cfcPreOc192FabToFabUCFifoUnFlws": cfcPreOc192FabToFabUCFifoUnFlws,
       "cfcPreOc192FabToFabMCFifoErrs": cfcPreOc192FabToFabMCFifoErrs,
       "cfcPreOc192FabToFabBmaPEs": cfcPreOc192FabToFabBmaPEs,
       "cfcPreOc192FabToFabBmaHskErrs": cfcPreOc192FabToFabBmaHskErrs,
       "cfcPreOc192FabToFabUniDestMCRqs": cfcPreOc192FabToFabUniDestMCRqs,
       "cfcPreOc192FabToFabMultiDstUCRqs": cfcPreOc192FabToFabMultiDstUCRqs,
       "cfcPreOc192FabToFabEmptyDestRqs": cfcPreOc192FabToFabEmptyDestRqs,
       "cfcPreOc192FabFrFabTable": cfcPreOc192FabFrFabTable,
       "cfcPreOc192FabFrFabEntry": cfcPreOc192FabFrFabEntry,
       "cfcPreOc192FabFrFabCellFifoPEs": cfcPreOc192FabFrFabCellFifoPEs,
       "cfcPreOc192FabFrFabRedFifoPEs": cfcPreOc192FabFrFabRedFifoPEs,
       "cfcPreOc192FabFrFabRedFifoOvflws": cfcPreOc192FabFrFabRedFifoOvflws,
       "cfcPreOc192FabFrFabCellDrops": cfcPreOc192FabFrFabCellDrops,
       "cfcPreOc192Sca": cfcPreOc192Sca,
       "cfcPreOc192ScaTable": cfcPreOc192ScaTable,
       "cfcPreOc192ScaEntry": cfcPreOc192ScaEntry,
       "cfcPreOc192ScaReSyncDelay": cfcPreOc192ScaReSyncDelay,
       "cfcPreOc192ScaLOSLog": cfcPreOc192ScaLOSLog,
       "cfcPreOc192Xbar": cfcPreOc192Xbar,
       "cfcPreOc192XbarTable": cfcPreOc192XbarTable,
       "cfcPreOc192XbarEntry": cfcPreOc192XbarEntry,
       "cfcPreOc192XbarIntrStatus": cfcPreOc192XbarIntrStatus,
       "cfcPreOc192XbarParityChkStatus": cfcPreOc192XbarParityChkStatus,
       "cfcOc192": cfcOc192,
       "cfcOc192Fab": cfcOc192Fab,
       "cfcOc192FabToFabTable": cfcOc192FabToFabTable,
       "cfcOc192FabToFabEntry": cfcOc192FabToFabEntry,
       "cfcOc192FabToFabMccDataPEs": cfcOc192FabToFabMccDataPEs,
       "cfcOc192FabToFabMccCmdPEs": cfcOc192FabToFabMccCmdPEs,
       "cfcOc192FabToFabBackPressurePEs": cfcOc192FabToFabBackPressurePEs,
       "cfcOc192FabToFabCellFifoOvFlws": cfcOc192FabToFabCellFifoOvFlws,
       "cfcOc192FabToFabCellFifoUnFlws": cfcOc192FabToFabCellFifoUnFlws,
       "cfcOc192FabToFabMccCmdSeqEndErrs": cfcOc192FabToFabMccCmdSeqEndErrs,
       "cfcOc192FabToFabMccCmdSeqStrErrs": cfcOc192FabToFabMccCmdSeqStrErrs,
       "cfcOc192FabFrFabTable": cfcOc192FabFrFabTable,
       "cfcOc192FabFrFabEntry": cfcOc192FabFrFabEntry,
       "cfcOc192FabFrFabPktLenErrs": cfcOc192FabFrFabPktLenErrs,
       "cfcOc192FabFrFabExtRamPEs": cfcOc192FabFrFabExtRamPEs,
       "cfcOc192FabFrFabPktLenPEs": cfcOc192FabFrFabPktLenPEs,
       "cfcOc192FabFrFabHdrSramPEs": cfcOc192FabFrFabHdrSramPEs,
       "cfcOc192FabFrFabTxCtrlPEs": cfcOc192FabFrFabTxCtrlPEs,
       "cfcOc192FabFrFabHdrFifoOvFlws": cfcOc192FabFrFabHdrFifoOvFlws,
       "cfcOc192FabFrFabExtSramOvFlws": cfcOc192FabFrFabExtSramOvFlws,
       "cfcOc192FabFrFabFirstLastErrs": cfcOc192FabFrFabFirstLastErrs,
       "cfcOc192FabFrFabSeqErrs": cfcOc192FabFrFabSeqErrs,
       "cfcOc192FabFrFabSliTable": cfcOc192FabFrFabSliTable,
       "cfcOc192FabFrFabSliEntry": cfcOc192FabFrFabSliEntry,
       "cfcOc192FabFrFabSliSwitchIndex": cfcOc192FabFrFabSliSwitchIndex,
       "cfcOc192FabFrFabSliXorErrs": cfcOc192FabFrFabSliXorErrs,
       "cfcOc192FabFrFabSliCellDrops": cfcOc192FabFrFabSliCellDrops,
       "cfcOc192FabFrFabStatTable": cfcOc192FabFrFabStatTable,
       "cfcOc192FabFrFabStatEntry": cfcOc192FabFrFabStatEntry,
       "cfcOc192FabFrFabStatLCIndex": cfcOc192FabFrFabStatLCIndex,
       "cfcOc192FabFrFabStatUCHiPktDrops": cfcOc192FabFrFabStatUCHiPktDrops,
       "cfcOc192FabFrFabStatUCLoPktDrops": cfcOc192FabFrFabStatUCLoPktDrops,
       "cfcOc192FabFrFabStatMCHiPktDrops": cfcOc192FabFrFabStatMCHiPktDrops,
       "cfcOc192FabFrFabStatMCLoPktDrops": cfcOc192FabFrFabStatMCLoPktDrops,
       "cfcOc192Sca": cfcOc192Sca,
       "cfcOc192ScaTable": cfcOc192ScaTable,
       "cfcOc192ScaEntry": cfcOc192ScaEntry,
       "cfcOc192ScaRotationPeriod": cfcOc192ScaRotationPeriod,
       "cfcOc192ScaDisableGrants": cfcOc192ScaDisableGrants,
       "cfcOc192Xbar": cfcOc192Xbar,
       "cfcOc192XbarTable": cfcOc192XbarTable,
       "cfcOc192XbarEntry": cfcOc192XbarEntry,
       "cfcOc192XbarCtrlLOSStatus": cfcOc192XbarCtrlLOSStatus,
       "cfcOc192XbarCtrlCRCErr": cfcOc192XbarCtrlCRCErr,
       "cfcNotif": cfcNotif,
       "cfcNotifEnable": cfcNotifEnable,
       "ciscoFabricC12kMIBConform": ciscoFabricC12kMIBConform,
       "ciscoFabricC12kMIBCompliances": ciscoFabricC12kMIBCompliances,
       "ciscoFabricC12kMIBCompliance": ciscoFabricC12kMIBCompliance,
       "ciscoFabricC12kMIBGroups": ciscoFabricC12kMIBGroups,
       "ciscoFabricC12kGlobalGroup": ciscoFabricC12kGlobalGroup,
       "ciscoFabricC12kFiaGroup": ciscoFabricC12kFiaGroup,
       "ciscoFabricC12kScaGroup": ciscoFabricC12kScaGroup,
       "ciscoFabricC12kXbarGroup": ciscoFabricC12kXbarGroup,
       "ciscoFabricC12kPreOc192FiaGroup": ciscoFabricC12kPreOc192FiaGroup,
       "ciscoFabricC12kPreOc192ScaGroup": ciscoFabricC12kPreOc192ScaGroup,
       "ciscoFabricC12kPreOc192XbarGroup": ciscoFabricC12kPreOc192XbarGroup,
       "ciscoFabricC12kOc192FiaGroup": ciscoFabricC12kOc192FiaGroup,
       "ciscoFabricC12kOc192LCGroup": ciscoFabricC12kOc192LCGroup,
       "ciscoFabricC12kOc192ScaGroup": ciscoFabricC12kOc192ScaGroup,
       "ciscoFabricC12kOc192XbarGroup": ciscoFabricC12kOc192XbarGroup,
       "ciscoFabricC12kNotifEnableGroup": ciscoFabricC12kNotifEnableGroup,
       "ciscoFabricC12kNotifGroup": ciscoFabricC12kNotifGroup}
)
