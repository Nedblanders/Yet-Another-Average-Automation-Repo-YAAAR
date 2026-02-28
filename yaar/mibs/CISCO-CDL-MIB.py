# SNMP MIB module (CISCO-CDL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CDL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:09:11 2026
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
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoCdlMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 88)
)
if mibBuilder.loadTexts:
    ciscoCdlMIB.setRevisions(
        ("2002-10-02 00:00",
         "2002-05-30 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCdlMIB.setLastUpdated("200210020000Z")
if mibBuilder.loadTexts:
    ciscoCdlMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCdlMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: cs-dwdm@cisco.com")
if mibBuilder.loadTexts:
    ciscoCdlMIB.setDescription("This MIB module defines objects to manage Converged Data Link (CDL). CDL provides OAM&P (Operation, Administration, Maintenance and Provisioning) in Ethernet packet-based optical networks without a SONET/SDH layer. The CDL functionality can be divided into the following categories: APS/Defect Indications: The CDL frame carries defect indication bits and provides signalling mechanism support for automatic protection switching. Message Channel: The message channel is used to carry control (e.g. routing, signalling) and management traffic. Packet-by-packet multiplexing of multiple data flows: CDL uses one or two octets to identify the elementary packet stream that this packet belongs to. This allows more than one elementary packet stream to share the bandwidth on a CDL enabled interface. This MIB defines objects to manage Defect Indications and the Packet-by-packet Multiplexing feature. The CDL Message channel is modeled as a separate interface and should be controlled using the IF-MIB and other MIBs for managing IP. This MIB does not provide a mechanism to manage the CDL message channel. APS configuration and monitoring can be done using the CISCO-APS-MIB and CISCO-APS-EXT-MIB. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CoCdlAggDefectIndStatus(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("hopByHopForwardDefect", 0),
          ("hopByHopBackwardDefect", 1),
          ("endToEndAggPathForwardDefect", 2))
    )
    if mibBuilder.loadTexts:
        description = "This reflects the status of the aggregate defect indication bits, i.e., those defect indication bits defined to reflect the protection hop and aggregate path status in the CDL OAM field. The status of the end-to-end backward defect indication bit (BDI-E) is not included, since this status may vary for each elementary packet stream present at a CDL enabled interface. (MSB) (LSB) 7 6 5 4 3 2 1 0 +----------------------+ | | +----------------------+ | | | | | +-- FDI-H hop-by-hop forward defect | | indication | +----- BDI-H hop-by-hop backward defect | indication +-------- FDI-E end-to-end (aggregate path) forward defect indication A bit value of '1' indicates the presence of a defect. A bit value of '0' indicates the absence of a defect. "


class CoCdlFlowDefectIndStatus(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("endToEndPathImplicitFwdDefect", 0),
          ("endToEndPathBackwardDefect", 1))
    )
    if mibBuilder.loadTexts:
        description = "This reflects the status of the CDL flow defect indications. The end-to-end path forward defect indication is implicit, i.e. it is not signalled using a bit. An end-to-end path forward defect is inferred when no CDL Ethernet or Idle packets with a given CDL flow identifier value are received over a pre-determined length of time. The end-to-end path backward defect indication is signalled using one of the CDL Defect Indication bits in the CDL OAM field. (MSB) (LSB) 7 6 5 4 3 2 1 0 +----------------------+ | | +----------------------+ | | | +-- implicit end-to-end path forward | defect indication +----- BDI-E end-to-end path backward defect indication A bit value of '1' indicates the presence of a defect. A bit value of '0' indicates the absence of a defect. "


class CoCdlNodeBehavior(TextualConvention, Integer32):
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
        *(("endOfAggPath", 1),
          ("endOfHop", 2),
          ("cdlRegenerator", 3))
    )

    if mibBuilder.loadTexts:
        description = "A network element can take on one of three roles for each CDL enabled interface: endOfHop endOfAggPath cdlRegenerator endOfHop: Indicates that this network element acts as a CDL Hop Terminating Network Element but not as a CDL Aggregate Path Terminating Network Element, at this interface. A CDL Hop Terminating Network Element is a network element that terminates (generates in one direction and consumes in another direction) OAM information associated with a Hop at an interface. A network element will be designated a Hop Terminating Network Element at an interface only if it meets one of the following conditions: (1) It is an Aggregate Path Terminating Network Element, (2) It carries out Hop-by-hop Automatic Protection Switching (APS), or (3) It has been configured to be a Hop Terminating Network Element. This may be desirable at administrative boundaries between networks, for example, in order to limit the span of the hop-by-hop backward defect indication to the interface between the two networks. endOfAggPath: Indicates that this network element acts as a CDL Aggregate Path Terminating Network Element that terminates (generates in one direction and consumes in another direction) OAM information associated with an Aggregate Path (as well as OAM information associated with a Hop), at this interface. A network element will be designated an Aggregate Path Terminating network element at an interface only if it: (1) applies/removes the CDL Ethernet encapsulation, or (2) demultiplexes the arriving aggregate packet stream into elementary packet streams, and multiplexes two or more elementary packet streams into the departing packet stream. cdlRegenerator: A CDL Regenerator transmits a regenerated input packet stream. It monitors integrity of the CDL header and generates CDL alarms (FDI-H) if the incoming packet stream fails. It also terminates the CDL Message Channel. "


class CoCdlFlowIdentifier(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )

    if mibBuilder.loadTexts:
        description = "A CDL Flow Identifier value that is used to differentiate one elementary packet stream from other elementary packet streams carried on a CDL enabled interface. This value is carried in the CDL header of packets belonging to this elementary packet stream. "


# MIB Managed Objects in the order of their OIDs

_CoCdlMIBNotifications_ObjectIdentity = ObjectIdentity
coCdlMIBNotifications = _CoCdlMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 0)
)
_CoCdlMIBObjects_ObjectIdentity = ObjectIdentity
coCdlMIBObjects = _CoCdlMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1)
)
_CoCdlBaseGroup_ObjectIdentity = ObjectIdentity
coCdlBaseGroup = _CoCdlBaseGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1)
)
_CoCdlIntfTable_Object = MibTable
coCdlIntfTable = _CoCdlIntfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 1)
)
if mibBuilder.loadTexts:
    coCdlIntfTable.setStatus("current")
if mibBuilder.loadTexts:
    coCdlIntfTable.setDescription("This table provides objects to configure and monitor CDL on an Ethernet interface. ")
_CoCdlIntfEntry_Object = MibTableRow
coCdlIntfEntry = _CoCdlIntfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 1, 1)
)
coCdlIntfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    coCdlIntfEntry.setStatus("current")
if mibBuilder.loadTexts:
    coCdlIntfEntry.setDescription("An entry in the CDL Interface Table, providing objects to configure and monitor CDL on an Ethernet interface. An entry exists for each CDL capable Ethernet interface. ")
_CoCdlAdminStatus_Type = TruthValue
_CoCdlAdminStatus_Object = MibTableColumn
coCdlAdminStatus = _CoCdlAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 1, 1, 1),
    _CoCdlAdminStatus_Type()
)
coCdlAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coCdlAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    coCdlAdminStatus.setDescription("Enables/disables CDL on this interface. When this object is set to 'true', CDL is enabled on this interface. When this object is set to 'false', CDL is disabled on this interface. When CDL is enabled, the following actions are taken: 1) When a non-CDL packet is progressed to this interface for transmission, the Ethernet packet is modified to carry the CDL header. Similarly, when a received packet is progressed from this interface to a non-CDL interface, the CDL header is removed from the Ethernet packet. 2) Processing of CDL defect indications is activated. 3) The CDL Message Channel used to carry control (e.g. routing, signalling) and management traffic is activated. The SNMP agent creates an interface that represents the CDL Message Channel. The interface representing the CDL Message Channel is shown as a higher layer interface, with ifType 'propPointToPointSerial', residing above this CDL enabled interface in the ifStackTable in the IF-MIB. 4) The CDL APS Channel is activated, if supported and APS is configured for this interface. 5) Transport of multiple data flows (i.e. packet-by-packet multiplexing) is activated, if this capability is supported on this interface. When CDL is disabled, only traditional (non-CDL) Ethernet packets are transported, all packets on this interface are treated as one Ethernet data flow, and the interface representing the CDL message channel is deleted. ")


class _CoCdlForceEndOfHop_Type(TruthValue):
    """Custom type coCdlForceEndOfHop based on TruthValue"""
    defaultValue = 2


_CoCdlForceEndOfHop_Type.__name__ = "TruthValue"
_CoCdlForceEndOfHop_Object = MibTableColumn
coCdlForceEndOfHop = _CoCdlForceEndOfHop_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 1, 1, 2),
    _CoCdlForceEndOfHop_Type()
)
coCdlForceEndOfHop.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coCdlForceEndOfHop.setStatus("current")
if mibBuilder.loadTexts:
    coCdlForceEndOfHop.setDescription("When set to 'true', this object forces CDL Hop Terminating behavior at this interface. A CDL Hop Terminating Network Element terminates (generates in one direction and consumes in another direction) hop-by-hop CDL Defect Indications at an interface. When this object is set to 'false', this network element may still act as a CDL Hop Terminating Network Element at this interface, if either 1) Automatic Protection Switching (APS) has been configured for this interface, or 2) this network element is an Aggregate Path Terminating Network Element at this interface. It is recommended to force CDL Hop Terminating behavior at administrative boundaries. This ensures that the hop-by-hop CDL Defect Indications (FDI-H and BDI-H) between two administrative domains reflect only errors that occur between the domains, even if APS is not configured for this interface. ")
_CoCdlNodeBehavior_Type = CoCdlNodeBehavior
_CoCdlNodeBehavior_Object = MibTableColumn
coCdlNodeBehavior = _CoCdlNodeBehavior_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 1, 1, 3),
    _CoCdlNodeBehavior_Type()
)
coCdlNodeBehavior.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coCdlNodeBehavior.setStatus("current")
if mibBuilder.loadTexts:
    coCdlNodeBehavior.setDescription("This object indicates the current CDL defect indication behavior of this network element, at this interface. A network element can take on one of three roles at a CDL enabled interface: Aggregate Path Terminating Network Element (endOfAggPath), Hop Terminating Network Element (endOfHop), or CDL Regenerator. ")
_CoCdlRxAggDefectIndCurrStatus_Type = CoCdlAggDefectIndStatus
_CoCdlRxAggDefectIndCurrStatus_Object = MibTableColumn
coCdlRxAggDefectIndCurrStatus = _CoCdlRxAggDefectIndCurrStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 1, 1, 4),
    _CoCdlRxAggDefectIndCurrStatus_Type()
)
coCdlRxAggDefectIndCurrStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coCdlRxAggDefectIndCurrStatus.setStatus("current")
if mibBuilder.loadTexts:
    coCdlRxAggDefectIndCurrStatus.setDescription("This object reflects the current status of the CDL Defect Indication bits received on this interface. ")
_CoCdlRxAggDefectIndLastChange_Type = TimeStamp
_CoCdlRxAggDefectIndLastChange_Object = MibTableColumn
coCdlRxAggDefectIndLastChange = _CoCdlRxAggDefectIndLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 1, 1, 5),
    _CoCdlRxAggDefectIndLastChange_Type()
)
coCdlRxAggDefectIndLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coCdlRxAggDefectIndLastChange.setStatus("current")
if mibBuilder.loadTexts:
    coCdlRxAggDefectIndLastChange.setDescription("This object specifies the value of sysUpTime at the last time there was a change in the value of coCdlRxAggDefectIndCurrStatus. ")
_CoCdlTxAggDefectIndCurrStatus_Type = CoCdlAggDefectIndStatus
_CoCdlTxAggDefectIndCurrStatus_Object = MibTableColumn
coCdlTxAggDefectIndCurrStatus = _CoCdlTxAggDefectIndCurrStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 1, 1, 6),
    _CoCdlTxAggDefectIndCurrStatus_Type()
)
coCdlTxAggDefectIndCurrStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coCdlTxAggDefectIndCurrStatus.setStatus("current")
if mibBuilder.loadTexts:
    coCdlTxAggDefectIndCurrStatus.setDescription("This object reflects the current status of the CDL Defect Indication bits transmitted on this interface. ")
_CoCdlTxAggDefectIndLastChange_Type = TimeStamp
_CoCdlTxAggDefectIndLastChange_Object = MibTableColumn
coCdlTxAggDefectIndLastChange = _CoCdlTxAggDefectIndLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 1, 1, 7),
    _CoCdlTxAggDefectIndLastChange_Type()
)
coCdlTxAggDefectIndLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coCdlTxAggDefectIndLastChange.setStatus("current")
if mibBuilder.loadTexts:
    coCdlTxAggDefectIndLastChange.setDescription("This object specifies the value of sysUpTime at the last time there was a change in the value of coCdlTxAggDefectIndCurrStatus. ")
_CoCdlTransmitMaxFlowIdentifier_Type = CoCdlFlowIdentifier
_CoCdlTransmitMaxFlowIdentifier_Object = MibTableColumn
coCdlTransmitMaxFlowIdentifier = _CoCdlTransmitMaxFlowIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 1, 1, 8),
    _CoCdlTransmitMaxFlowIdentifier_Type()
)
coCdlTransmitMaxFlowIdentifier.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coCdlTransmitMaxFlowIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    coCdlTransmitMaxFlowIdentifier.setDescription("A CDL enabled interface can aggregate packet streams (called elementary packet streams) from multiple interfaces. CDL uses one or two octets to identify the elementary packet stream that this packet belongs to (called the flow identifier). This object identifies the maximum value that can be assigned to the CDL flow identifier for a packet transmitted on this interface. ")
_CoCdlReceiveMaxFlowIdentifier_Type = CoCdlFlowIdentifier
_CoCdlReceiveMaxFlowIdentifier_Object = MibTableColumn
coCdlReceiveMaxFlowIdentifier = _CoCdlReceiveMaxFlowIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 1, 1, 9),
    _CoCdlReceiveMaxFlowIdentifier_Type()
)
coCdlReceiveMaxFlowIdentifier.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coCdlReceiveMaxFlowIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    coCdlReceiveMaxFlowIdentifier.setDescription("A CDL enabled interface can aggregate packet streams (called elementary packet streams) from multiple interfaces. CDL uses one or two octets to identify the elementary packet stream that this packet belongs to (called the flow identifier). This object identifies the maximum value that can be assigned to the CDL flow identifier for a packet received on this interface. ")
_CoCdlRxHeaderCRCError_Type = Counter32
_CoCdlRxHeaderCRCError_Object = MibTableColumn
coCdlRxHeaderCRCError = _CoCdlRxHeaderCRCError_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 1, 1, 10),
    _CoCdlRxHeaderCRCError_Type()
)
coCdlRxHeaderCRCError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coCdlRxHeaderCRCError.setStatus("current")
if mibBuilder.loadTexts:
    coCdlRxHeaderCRCError.setDescription("The number of CDL frames received with CDL Header CRC errors. This object represents the lower word value of the counter associated with the number of CDL header CRC errors encountered in the receive direction. NOTE: The object coCdlRxHeaderCRCErrorOverflow contains the higher 32 bits of this counter value. SNMP v2c or v3 managers can use the coCdlHCRxHeaderCRCError object directly which is a 64 bit counter. ")
_CoCdlRxHeaderCRCErrorOverflow_Type = Counter32
_CoCdlRxHeaderCRCErrorOverflow_Object = MibTableColumn
coCdlRxHeaderCRCErrorOverflow = _CoCdlRxHeaderCRCErrorOverflow_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 1, 1, 11),
    _CoCdlRxHeaderCRCErrorOverflow_Type()
)
coCdlRxHeaderCRCErrorOverflow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coCdlRxHeaderCRCErrorOverflow.setStatus("current")
if mibBuilder.loadTexts:
    coCdlRxHeaderCRCErrorOverflow.setDescription("This object represents the higher word value of the counter associated with the number of CDL Header CRC errors encountered in the receive direction. NOTE: The object coCdlRxHecError contains the lower 32 bits of this counter value. If the error count is greater than 4,294,967,295, the higher word value will be stored in this object. SNMP v2c or v3 managers can use the coCdlHCRxHeaderCRCError object directly which is a 64 bit counter. ")
_CoCdlHCRxHeaderCRCError_Type = Counter64
_CoCdlHCRxHeaderCRCError_Object = MibTableColumn
coCdlHCRxHeaderCRCError = _CoCdlHCRxHeaderCRCError_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 1, 1, 12),
    _CoCdlHCRxHeaderCRCError_Type()
)
coCdlHCRxHeaderCRCError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coCdlHCRxHeaderCRCError.setStatus("current")
if mibBuilder.loadTexts:
    coCdlHCRxHeaderCRCError.setDescription("The number of CDL frames received with CDL Header CRC errors. This is a High Capacity (64 bit) version of the coCdlRxHeaderCRCError counter. ")
_CoCdlRxInvalidFlowID_Type = Counter32
_CoCdlRxInvalidFlowID_Object = MibTableColumn
coCdlRxInvalidFlowID = _CoCdlRxInvalidFlowID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 1, 1, 13),
    _CoCdlRxInvalidFlowID_Type()
)
coCdlRxInvalidFlowID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coCdlRxInvalidFlowID.setStatus("current")
if mibBuilder.loadTexts:
    coCdlRxInvalidFlowID.setDescription("This object counts the number of CDL Flow Identifier lookup errors in the receive direction. When a CDL interface multiplexes/demultiplexes more than one elementary packet stream, it uses the flow identifier in the CDL header. This error counter is incremented when a flow identifier value received on this interface does not map to any of the elementary packet streams demultiplexed by this interface. This object represents the lower word value of the counter associated with the number of CDL Flow Identifier lookup errors encountered in the receive direction. NOTE: The object coCdlRxInvalidFlowIDOverflow contains the higher 32 bits of this counter value. SNMP v2c or v3 managers can use the coCdlHCRxInvalidFlowID object directly which is a 64 bit counter. ")
_CoCdlRxInvalidFlowIDOverflow_Type = Counter32
_CoCdlRxInvalidFlowIDOverflow_Object = MibTableColumn
coCdlRxInvalidFlowIDOverflow = _CoCdlRxInvalidFlowIDOverflow_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 1, 1, 14),
    _CoCdlRxInvalidFlowIDOverflow_Type()
)
coCdlRxInvalidFlowIDOverflow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coCdlRxInvalidFlowIDOverflow.setStatus("current")
if mibBuilder.loadTexts:
    coCdlRxInvalidFlowIDOverflow.setDescription("This object represents the higher word value of the counter associated with the number of CDL Flow Identifier lookup errors encountered in the receive direction. NOTE: The object coCdlRxInvalidFlowID contains the lower 32 bits of this counter value. If the error count is greater than 4,294,967,295, the higher word value will be stored in this object. SNMP v2c or v3 managers can use the coCdlHCRxInvalidFlowID object directly which is a 64 bit counter. ")
_CoCdlHCRxInvalidFlowID_Type = Counter64
_CoCdlHCRxInvalidFlowID_Object = MibTableColumn
coCdlHCRxInvalidFlowID = _CoCdlHCRxInvalidFlowID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 1, 1, 15),
    _CoCdlHCRxInvalidFlowID_Type()
)
coCdlHCRxInvalidFlowID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coCdlHCRxInvalidFlowID.setStatus("current")
if mibBuilder.loadTexts:
    coCdlHCRxInvalidFlowID.setDescription("This object counts the number of CDL Flow Identifier lookup errors in the receive direction. When a CDL interface multiplexes/demultiplexes more than one elementary packet stream, it uses the flow identifier in the CDL header. This error counter is incremented when a flow identifier value received on this interface does not map to any of the elementary packet streams demultiplexed by this interface. This is a High Capacity (64 bit) version of the coCdlRxInvalidFlowID counter. ")
_CoCdlRxNonCdlPackets_Type = Counter32
_CoCdlRxNonCdlPackets_Object = MibTableColumn
coCdlRxNonCdlPackets = _CoCdlRxNonCdlPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 1, 1, 16),
    _CoCdlRxNonCdlPackets_Type()
)
coCdlRxNonCdlPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coCdlRxNonCdlPackets.setStatus("current")
if mibBuilder.loadTexts:
    coCdlRxNonCdlPackets.setDescription("This object counts the number of packets received without a CDL header on this interface. This counter is incremented only when CDL is enabled on this interface. This object represents the lower word value of the counter associated with the number of packets received without a CDL header on this interface. NOTE: The object coCdlRxNonCdlPacketsOverflow contains the higher 32 bits of this counter value. SNMP v2c or v3 managers can use the coCdlHCRxNonCdlPackets object directly which is a 64 bit counter. ")
_CoCdlRxNonCdlPacketsOverflow_Type = Counter32
_CoCdlRxNonCdlPacketsOverflow_Object = MibTableColumn
coCdlRxNonCdlPacketsOverflow = _CoCdlRxNonCdlPacketsOverflow_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 1, 1, 17),
    _CoCdlRxNonCdlPacketsOverflow_Type()
)
coCdlRxNonCdlPacketsOverflow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coCdlRxNonCdlPacketsOverflow.setStatus("current")
if mibBuilder.loadTexts:
    coCdlRxNonCdlPacketsOverflow.setDescription("This object represents the higher word value of the counter associated with the number of packets received without a CDL header on this interface. NOTE: The object coCdlRxNonCdlPackets contains the lower 32 bits of this counter value. If the error count is greater than 4,294,967,295, the higher word value will be stored in this object. SNMP v2c or v3 managers can use the coCdlHCRxNonCdlPackets object directly which is a 64 bit counter. ")
_CoCdlHCRxNonCdlPackets_Type = Counter64
_CoCdlHCRxNonCdlPackets_Object = MibTableColumn
coCdlHCRxNonCdlPackets = _CoCdlHCRxNonCdlPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 1, 1, 18),
    _CoCdlHCRxNonCdlPackets_Type()
)
coCdlHCRxNonCdlPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coCdlHCRxNonCdlPackets.setStatus("current")
if mibBuilder.loadTexts:
    coCdlHCRxNonCdlPackets.setDescription("This object counts the number of packets received without a CDL header on this interface. This counter is incremented only when CDL is enabled on this interface. This is a High Capacity (64 bit) version of the coCdlRxNonCdlPackets counter. ")


class _CoCdlDefectIndNotifyEnable_Type(Integer32):
    """Custom type coCdlDefectIndNotifyEnable based on Integer32"""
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
        *(("disabled", 1),
          ("enabledAtTerminatingInterfaces", 2),
          ("enabledAtAllInterfaces", 3))
    )


_CoCdlDefectIndNotifyEnable_Type.__name__ = "Integer32"
_CoCdlDefectIndNotifyEnable_Object = MibScalar
coCdlDefectIndNotifyEnable = _CoCdlDefectIndNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 2),
    _CoCdlDefectIndNotifyEnable_Type()
)
coCdlDefectIndNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coCdlDefectIndNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    coCdlDefectIndNotifyEnable.setDescription("This object indicates whether a change in the received CDL Defect Indications, including the implicit end-to-end path defect indication as well as the CDL defect indication bits in the CDL OAM field, causes a notification to be generated. disabled: Received CDL aggregate defect indication bit changes do not cause coCdlRxAggDefectIndChange notifications to be generated, and CDL flow defect indication changes from the CDL network at path terminating interfaces do not cause coCdlFromCdlNetFlowDIChange notifications to be generated. enabledAtTerminatingInterfaces: A coCdlRxAggDefectIndChange notification is generated whenever - the received hop-by-hop forward defect indication (FDI-H) or the received hop-by-hop backward defect indication bit (BDI-H) changes at a hop terminating interface, or - the received end-to-end (aggregate path) defect indication bit (FDI-E) changes at an aggregate path terminating interface. A coCdlFromCdlNetFlowDIChange notification is generated whenever a CDL flow defect indication, i.e. implicit end-to-end path forward defect indication or end-to-end path backward defect indication bit, from the CDL network changes at a path terminating interface. enabledAtAllInterfaces: a coCdlRxAggDefectIndChange notification is generated whenever a received CDL aggregate defect indication bit changes on any interface, and a coCdlFromCdlNetFlowDIChange notification is generated whenever a CDL flow defect indication, i.e. implicit end-to-end path forward defect indication or end-to-end path backward defect indication bit, from the CDL network changes at a path terminating interface. To minimize the probability of prematurely reacting to momentary signal variations, a soak time may be incorporated into the notification in the following manner. A notification is generated after a defect is first detected, when the defect persists for a period of time that exceeds the set soak interval specified by coCdlDefectIndSetSoakInterval. A notification is generated after a defect stops being detected, when the defect does not appear over a period of time that exceeds the clear soak interval specified by coCdlDefectIndClearSoakInterval. When changes in CDL defect indications are received for multiple interfaces within a short time span, notifications should be deferred so that each notification is generated at least one coCdlDINotifyThrottleInterval after the previous notification. ")


class _CoCdlDefectIndSetSoakInterval_Type(Unsigned32):
    """Custom type coCdlDefectIndSetSoakInterval based on Unsigned32"""
    defaultValue = 2500

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 60000),
    )


_CoCdlDefectIndSetSoakInterval_Type.__name__ = "Unsigned32"
_CoCdlDefectIndSetSoakInterval_Object = MibScalar
coCdlDefectIndSetSoakInterval = _CoCdlDefectIndSetSoakInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 3),
    _CoCdlDefectIndSetSoakInterval_Type()
)
coCdlDefectIndSetSoakInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coCdlDefectIndSetSoakInterval.setStatus("current")
if mibBuilder.loadTexts:
    coCdlDefectIndSetSoakInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    coCdlDefectIndSetSoakInterval.setDescription("To minimize the probability of prematurely reacting to momentary signal variations, a soak time may be incorporated into the defect indications. The indication is set when the defect persists for a period of time that exceeds the set soak interval. ")


class _CoCdlDefectIndClearSoakInterval_Type(Unsigned32):
    """Custom type coCdlDefectIndClearSoakInterval based on Unsigned32"""
    defaultValue = 10000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 60000),
    )


_CoCdlDefectIndClearSoakInterval_Type.__name__ = "Unsigned32"
_CoCdlDefectIndClearSoakInterval_Object = MibScalar
coCdlDefectIndClearSoakInterval = _CoCdlDefectIndClearSoakInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 4),
    _CoCdlDefectIndClearSoakInterval_Type()
)
coCdlDefectIndClearSoakInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coCdlDefectIndClearSoakInterval.setStatus("current")
if mibBuilder.loadTexts:
    coCdlDefectIndClearSoakInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    coCdlDefectIndClearSoakInterval.setDescription("To minimize the probability of prematurely reacting to momentary signal variations, a soak time may be incorporated into the defect indications. The indication is cleared when no defect occurs over a period of time that exceeds the clear soak interval. ")


class _CoCdlDINotifyThrottleInterval_Type(Unsigned32):
    """Custom type coCdlDINotifyThrottleInterval based on Unsigned32"""
    defaultValue = 1000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 60000),
    )


_CoCdlDINotifyThrottleInterval_Type.__name__ = "Unsigned32"
_CoCdlDINotifyThrottleInterval_Object = MibScalar
coCdlDINotifyThrottleInterval = _CoCdlDINotifyThrottleInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 1, 5),
    _CoCdlDINotifyThrottleInterval_Type()
)
coCdlDINotifyThrottleInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coCdlDINotifyThrottleInterval.setStatus("current")
if mibBuilder.loadTexts:
    coCdlDINotifyThrottleInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    coCdlDINotifyThrottleInterval.setDescription("The minimum time interval between generation of successive CDL defect indication 'notification-events' by this agent. A 'notification-event' is the transmission of a single trap or inform PDU to a list of notification destinations. If more than one change occurs within a short time span, for for example if hop-by-hop forward defect indications are received for multiple interfaces, then notification-events for these changes should be deferred by the agent so that each notification-event occurs at least one throttle interval after the previous notification-event. At the end of each throttle interval, one notification-event should be generated if the current defect indication state on any interface is different from the last state indicated in a notification-event. In such a case, another throttle interval is started immediately. ")
_CoCdlFlowTermGroup_ObjectIdentity = ObjectIdentity
coCdlFlowTermGroup = _CoCdlFlowTermGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 2)
)
_CoCdlFlowTermTable_Object = MibTable
coCdlFlowTermTable = _CoCdlFlowTermTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 2, 1)
)
if mibBuilder.loadTexts:
    coCdlFlowTermTable.setStatus("current")
if mibBuilder.loadTexts:
    coCdlFlowTermTable.setDescription("This table contains objects used to manage logical or physical interfaces representing elementary packet streams at the point where the CDL path defect indications are terminated. Typically, this is a point where the CDL Ethernet encapsulation is applied and removed. This can also be a point between a part of the CDL network that supports packet-by-packet multiplexing, and a part of the CDL network that does not support packet-by-packet multiplexing. Several elementary packet streams (from multiple logical or physical path terminating interfaces) may be multiplexed into an aggregate packet stream before being transmitted out of this network element, towards the rest of the CDL network. (1) +---------------+ ------>|\\ | Aggregate CDL packet stream : | +----------\\ | ------>|-------------==|======> towards CDL network : | +----------/ | (A) ------>|/ | (N) +---------------+ In the figure above, interface 'A' aggregates the elementary packet streams from interfaces '1' through 'N'. A row in this table exists for each path terminating interface carrying an elementary packet stream. In the figure above, these interfaces are labeled '1' through 'N'. The relationship between the aggregating interface 'A' and an interface carrying an elementary packet stream is not specified in this table. It could be derived from the ifstackTable, or from a cross connect MIB supported by the platform, or from any other means suitable to the platform. ")
_CoCdlFlowTermEntry_Object = MibTableRow
coCdlFlowTermEntry = _CoCdlFlowTermEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 2, 1, 1)
)
coCdlFlowTermEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    coCdlFlowTermEntry.setStatus("current")
if mibBuilder.loadTexts:
    coCdlFlowTermEntry.setDescription("An entry that contains objects used to manage a logical or physical interface representing a single elementary packet stream at the point where the CDL path defect indications are terminated. Typically, this is a point where the CDL Ethernet encapsulation is applied and removed. This can also be a point between a part of the CDL network that supports packet-by-packet multiplexing, and a part of the CDL network that does not support packet-by-packet multiplexing. This interface may have ifType value other than 'ethernetCsmacd', if traffic from a non-Ethernet protocol is received on this interface and then encapsulated (or otherwise interworked) in Ethernet and then CDL, before being progressed into the CDL network. ")
_CoCdlFromCdlNetFlowIdentifier_Type = CoCdlFlowIdentifier
_CoCdlFromCdlNetFlowIdentifier_Object = MibTableColumn
coCdlFromCdlNetFlowIdentifier = _CoCdlFromCdlNetFlowIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 2, 1, 1, 1),
    _CoCdlFromCdlNetFlowIdentifier_Type()
)
coCdlFromCdlNetFlowIdentifier.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coCdlFromCdlNetFlowIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    coCdlFromCdlNetFlowIdentifier.setDescription("This object specifies the flow identifier value received from the CDL network that identifies this elementary packet stream at this interface. Note that if CDL is not enabled on this interface, this represents the flow identifier value passed to this interface from the cross connect fabric. If the cross connect fabric does not map the flow identifier value for this elementary packet stream, this is the value passed from the CDL aggregation interface on the other side of the cross connect. ")
_CoCdlToCdlNetFlowIdentifier_Type = CoCdlFlowIdentifier
_CoCdlToCdlNetFlowIdentifier_Object = MibTableColumn
coCdlToCdlNetFlowIdentifier = _CoCdlToCdlNetFlowIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 2, 1, 1, 2),
    _CoCdlToCdlNetFlowIdentifier_Type()
)
coCdlToCdlNetFlowIdentifier.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coCdlToCdlNetFlowIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    coCdlToCdlNetFlowIdentifier.setDescription("This object specifies the flow identifier value set in CDL packets in this elementary packet stream that are progressed from this interface towards the CDL network. Note that if CDL is not enabled on this interface, this represents the flow identifier value passed to the fabric that cross connects this packet stream onto a CDL aggregation interface. ")
_CoCdlFromCdlNetFlowDICurrStatus_Type = CoCdlFlowDefectIndStatus
_CoCdlFromCdlNetFlowDICurrStatus_Object = MibTableColumn
coCdlFromCdlNetFlowDICurrStatus = _CoCdlFromCdlNetFlowDICurrStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 2, 1, 1, 3),
    _CoCdlFromCdlNetFlowDICurrStatus_Type()
)
coCdlFromCdlNetFlowDICurrStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coCdlFromCdlNetFlowDICurrStatus.setStatus("current")
if mibBuilder.loadTexts:
    coCdlFromCdlNetFlowDICurrStatus.setDescription("This object reflects the current status of the CDL flow defect indications received from the CDL network, at this interface. Note that the end-to-end path forward defect indication is implicit, i.e. it is not signalled using a bit. An end-to-end path forward defect is inferred when no CDL Ethernet or Idle packets are received with the flow identifier value specified by coCdlFromCdlNetFlowIdentifier, over a pre-determined length of time. ")
_CoCdlFromCdlNetFlowDILastChange_Type = TimeStamp
_CoCdlFromCdlNetFlowDILastChange_Object = MibTableColumn
coCdlFromCdlNetFlowDILastChange = _CoCdlFromCdlNetFlowDILastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 2, 1, 1, 4),
    _CoCdlFromCdlNetFlowDILastChange_Type()
)
coCdlFromCdlNetFlowDILastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coCdlFromCdlNetFlowDILastChange.setStatus("current")
if mibBuilder.loadTexts:
    coCdlFromCdlNetFlowDILastChange.setDescription("This object specifies the value of sysUpTime at the last time there was a change in the value of coCdlFromCdlNetFlowDICurrStatus. ")
_CoCdlToCdlNetFlowDICurrStatus_Type = CoCdlFlowDefectIndStatus
_CoCdlToCdlNetFlowDICurrStatus_Object = MibTableColumn
coCdlToCdlNetFlowDICurrStatus = _CoCdlToCdlNetFlowDICurrStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 2, 1, 1, 5),
    _CoCdlToCdlNetFlowDICurrStatus_Type()
)
coCdlToCdlNetFlowDICurrStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coCdlToCdlNetFlowDICurrStatus.setStatus("current")
if mibBuilder.loadTexts:
    coCdlToCdlNetFlowDICurrStatus.setDescription("This object reflects the current status of the CDL flow defect indications progressed towards the CDL network from this interface. Note that the end-to-end path forward defect indication is implicit, i.e. it is not signalled using a bit. An end-to-end path forward defect is indicated by stopping transmission of CDL Ethernet and Idle packets with the flow identifier value specified by coCdlToCdlNetFlowIdentifier. ")
_CoCdlToCdlNetFlowDILastChange_Type = TimeStamp
_CoCdlToCdlNetFlowDILastChange_Object = MibTableColumn
coCdlToCdlNetFlowDILastChange = _CoCdlToCdlNetFlowDILastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 2, 1, 1, 6),
    _CoCdlToCdlNetFlowDILastChange_Type()
)
coCdlToCdlNetFlowDILastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coCdlToCdlNetFlowDILastChange.setStatus("current")
if mibBuilder.loadTexts:
    coCdlToCdlNetFlowDILastChange.setDescription("This object specifies the value of sysUpTime at the last time there was a change in the value of coCdlToCdlNetFlowDICurrStatus. ")
_CoCdlFromCdlNetEthernetCRC_Type = Counter32
_CoCdlFromCdlNetEthernetCRC_Object = MibTableColumn
coCdlFromCdlNetEthernetCRC = _CoCdlFromCdlNetEthernetCRC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 2, 1, 1, 7),
    _CoCdlFromCdlNetEthernetCRC_Type()
)
coCdlFromCdlNetEthernetCRC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coCdlFromCdlNetEthernetCRC.setStatus("current")
if mibBuilder.loadTexts:
    coCdlFromCdlNetEthernetCRC.setDescription("This object represents the lower word value of the counter that provides a count of Ethernet packets with CRC errors, for an elementary packet stream, at the point where the CDL header is removed. When Ethernet is used as an encapsulation for transport of non-Ethernet protocols, this is the number of Ethernet CRC errors, before the Ethernet encapsulation is removed and the resulting traffic for the underlying protocol is transmitted out this interface. NOTE: The object coCdlFromCdlNetEthernetCRCOvrflw contains the higher 32 bits of this counter value. SNMP v2c or v3 managers can use the coCdlFromCdlNetHCEthernetCRC object directly which is a 64 bit counter. ")
_CoCdlFromCdlNetEthernetCRCOvrflw_Type = Counter32
_CoCdlFromCdlNetEthernetCRCOvrflw_Object = MibTableColumn
coCdlFromCdlNetEthernetCRCOvrflw = _CoCdlFromCdlNetEthernetCRCOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 2, 1, 1, 8),
    _CoCdlFromCdlNetEthernetCRCOvrflw_Type()
)
coCdlFromCdlNetEthernetCRCOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coCdlFromCdlNetEthernetCRCOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    coCdlFromCdlNetEthernetCRCOvrflw.setDescription("This object represents the higher word value of the counter that provides a count of Ethernet packets with CRC errors, for an elementary packet stream, at the point where the CDL header is removed. When Ethernet is used as an encapsulation for transport of non-Ethernet protocols, this is the number of Ethernet CRC errors, before the Ethernet encapsulation is removed and the resulting traffic for the underlying protocol is transmitted out this interface. NOTE: The object coCdlFromCdlNetEthernetCRC contains the lower 32 bits of this counter value. SNMP v2c or v3 managers can use the coCdlFromCdlNetHCEthernetCRC object directly which is a 64 bit counter. ")
_CoCdlFromCdlNetHCEthernetCRC_Type = Counter64
_CoCdlFromCdlNetHCEthernetCRC_Object = MibTableColumn
coCdlFromCdlNetHCEthernetCRC = _CoCdlFromCdlNetHCEthernetCRC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 1, 2, 1, 1, 9),
    _CoCdlFromCdlNetHCEthernetCRC_Type()
)
coCdlFromCdlNetHCEthernetCRC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coCdlFromCdlNetHCEthernetCRC.setStatus("current")
if mibBuilder.loadTexts:
    coCdlFromCdlNetHCEthernetCRC.setDescription("This object provides a count of Ethernet packets with CRC errors, for an elementary packet stream, at the point where the CDL header is removed. When Ethernet is used as an encapsulation for transport of non-Ethernet protocols, this is the number of Ethernet CRC errors, before the Ethernet encapsulation is removed and the resulting traffic for the underlying protocol is transmitted out this interface. This is a High Capacity (64 bit) version of the coCdlFromCdlNetEthernetCRC counter. ")
_CoCdlMIBConformance_ObjectIdentity = ObjectIdentity
coCdlMIBConformance = _CoCdlMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 3)
)
_CoCdlMIBCompliances_ObjectIdentity = ObjectIdentity
coCdlMIBCompliances = _CoCdlMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 3, 1)
)
_CoCdlMIBGroups_ObjectIdentity = ObjectIdentity
coCdlMIBGroups = _CoCdlMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 3, 2)
)

# Managed Objects groups

coCdlMIBBaseGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 3, 2, 1)
)
coCdlMIBBaseGroup.setObjects(
      *(("CISCO-CDL-MIB", "coCdlAdminStatus"),
        ("CISCO-CDL-MIB", "coCdlNodeBehavior"),
        ("CISCO-CDL-MIB", "coCdlRxHeaderCRCError"),
        ("CISCO-CDL-MIB", "coCdlRxHeaderCRCErrorOverflow"),
        ("CISCO-CDL-MIB", "coCdlHCRxHeaderCRCError"),
        ("CISCO-CDL-MIB", "coCdlRxNonCdlPackets"),
        ("CISCO-CDL-MIB", "coCdlRxNonCdlPacketsOverflow"),
        ("CISCO-CDL-MIB", "coCdlHCRxNonCdlPackets"))
)
if mibBuilder.loadTexts:
    coCdlMIBBaseGroup.setStatus("current")
if mibBuilder.loadTexts:
    coCdlMIBBaseGroup.setDescription("A collection of objects used to control and monitor CDL on an Ethernet interface. ")

coCdlMIBFlowIdGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 3, 2, 2)
)
coCdlMIBFlowIdGroup.setObjects(
      *(("CISCO-CDL-MIB", "coCdlTransmitMaxFlowIdentifier"),
        ("CISCO-CDL-MIB", "coCdlReceiveMaxFlowIdentifier"),
        ("CISCO-CDL-MIB", "coCdlRxInvalidFlowID"),
        ("CISCO-CDL-MIB", "coCdlRxInvalidFlowIDOverflow"),
        ("CISCO-CDL-MIB", "coCdlHCRxInvalidFlowID"))
)
if mibBuilder.loadTexts:
    coCdlMIBFlowIdGroup.setStatus("current")
if mibBuilder.loadTexts:
    coCdlMIBFlowIdGroup.setDescription("A collection of objects used to manage packet-by-packet multiplexing on a CDL enabled interface. ")

coCdlMIBFlowTermGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 3, 2, 3)
)
coCdlMIBFlowTermGroup.setObjects(
      *(("CISCO-CDL-MIB", "coCdlFromCdlNetFlowIdentifier"),
        ("CISCO-CDL-MIB", "coCdlToCdlNetFlowIdentifier"),
        ("CISCO-CDL-MIB", "coCdlFromCdlNetFlowDICurrStatus"),
        ("CISCO-CDL-MIB", "coCdlFromCdlNetFlowDILastChange"),
        ("CISCO-CDL-MIB", "coCdlToCdlNetFlowDICurrStatus"),
        ("CISCO-CDL-MIB", "coCdlToCdlNetFlowDILastChange"))
)
if mibBuilder.loadTexts:
    coCdlMIBFlowTermGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    coCdlMIBFlowTermGroup.setDescription("A collection of objects to configure and monitor the status of elementary packet streams at path terminating interfaces. ")

coCdlDIConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 3, 2, 4)
)
coCdlDIConfigGroup.setObjects(
    ("CISCO-CDL-MIB", "coCdlForceEndOfHop")
)
if mibBuilder.loadTexts:
    coCdlDIConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    coCdlDIConfigGroup.setDescription("A collection of objects to configure CDL aggregate defect indication behavior. ")

coCdlDIAggMandatoryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 3, 2, 5)
)
coCdlDIAggMandatoryGroup.setObjects(
      *(("CISCO-CDL-MIB", "coCdlRxAggDefectIndCurrStatus"),
        ("CISCO-CDL-MIB", "coCdlRxAggDefectIndLastChange"),
        ("CISCO-CDL-MIB", "coCdlTxAggDefectIndCurrStatus"),
        ("CISCO-CDL-MIB", "coCdlTxAggDefectIndLastChange"),
        ("CISCO-CDL-MIB", "coCdlDefectIndNotifyEnable"),
        ("CISCO-CDL-MIB", "coCdlDefectIndSetSoakInterval"),
        ("CISCO-CDL-MIB", "coCdlDefectIndClearSoakInterval"),
        ("CISCO-CDL-MIB", "coCdlDINotifyThrottleInterval"))
)
if mibBuilder.loadTexts:
    coCdlDIAggMandatoryGroup.setStatus("current")
if mibBuilder.loadTexts:
    coCdlDIAggMandatoryGroup.setDescription("A collection of objects to monitor CDL aggregate defect indications. ")

coCdlMIBFlowTerm2Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 3, 2, 8)
)
coCdlMIBFlowTerm2Group.setObjects(
      *(("CISCO-CDL-MIB", "coCdlFromCdlNetFlowIdentifier"),
        ("CISCO-CDL-MIB", "coCdlToCdlNetFlowIdentifier"),
        ("CISCO-CDL-MIB", "coCdlFromCdlNetFlowDICurrStatus"),
        ("CISCO-CDL-MIB", "coCdlFromCdlNetFlowDILastChange"),
        ("CISCO-CDL-MIB", "coCdlToCdlNetFlowDICurrStatus"),
        ("CISCO-CDL-MIB", "coCdlToCdlNetFlowDILastChange"),
        ("CISCO-CDL-MIB", "coCdlFromCdlNetEthernetCRC"),
        ("CISCO-CDL-MIB", "coCdlFromCdlNetEthernetCRCOvrflw"),
        ("CISCO-CDL-MIB", "coCdlFromCdlNetHCEthernetCRC"))
)
if mibBuilder.loadTexts:
    coCdlMIBFlowTerm2Group.setStatus("current")
if mibBuilder.loadTexts:
    coCdlMIBFlowTerm2Group.setDescription("A collection of objects to configure and monitor the status of elementary packet streams at path terminating interfaces. ")


# Notification objects

coCdlRxAggDefectIndChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 0, 1)
)
coCdlRxAggDefectIndChange.setObjects(
      *(("CISCO-CDL-MIB", "coCdlRxAggDefectIndCurrStatus"),
        ("CISCO-CDL-MIB", "coCdlRxAggDefectIndLastChange"))
)
if mibBuilder.loadTexts:
    coCdlRxAggDefectIndChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    coCdlRxAggDefectIndChange.setDescription("This notification is sent when the value of the hop-by-hop forward defect indication (FDI-H), hop-by-hop backward defect indication (BDI-H), or end-to-end (aggregate path) forward defect indication (FDI-E) bit received on an interface changes. To minimize the probability of prematurely reacting to momentary signal variations, a soak time may be incorporated into the notification in the following manner. A notification is generated after a defect is first detected, when the defect persists for a period of time that exceeds the set soak interval specified by coCdlDefectIndSetSoakInterval. A notification is generated after a defect stops being detected, when the defect does not appear over a period of time that exceeds the clear soak interval specified by coCdlDefectIndClearSoakInterval. When changes in CDL defect indications are received for multiple interfaces within a short time span, notifications should be deferred so that each notification is generated at least one coCdlDINotifyThrottleInterval after the previous notification. ")

coCdlFromCdlNetFlowDIChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 0, 2)
)
coCdlFromCdlNetFlowDIChange.setObjects(
      *(("CISCO-CDL-MIB", "coCdlFromCdlNetFlowDICurrStatus"),
        ("CISCO-CDL-MIB", "coCdlFromCdlNetFlowDILastChange"))
)
if mibBuilder.loadTexts:
    coCdlFromCdlNetFlowDIChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    coCdlFromCdlNetFlowDIChange.setDescription("This notification is sent when the value of the received end-to-end path forward defect indication or the received end-to-end path backward defect indication changes. Note that the end-to-end path forward defect indication is implicit, i.e. it is not signalled using a bit. An end-to-end path forward defect is inferred when no CDL Ethernet or Idle packets are received over a pre-determined length of time. To minimize the probability of prematurely reacting to momentary signal variations, a soak time may be incorporated into the notification in the following manner. A notification is generated after a defect is first detected, when the defect persists for a period of time that exceeds the set soak interval specified by coCdlDefectIndSetSoakInterval. A notification is generated after a defect stops being detected, when the defect does not appear over a period of time that exceeds the clear soak interval specified by coCdlDefectIndClearSoakInterval. When changes in CDL defect indications are received for multiple interfaces within a short time span, notifications should be deferred so that each notification is generated at least one coCdlDINotifyThrottleInterval after the previous notification. ")


# Notifications groups

coCdlDIAggNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 3, 2, 6)
)
coCdlDIAggNotifGroup.setObjects(
    ("CISCO-CDL-MIB", "coCdlRxAggDefectIndChange")
)
if mibBuilder.loadTexts:
    coCdlDIAggNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    coCdlDIAggNotifGroup.setDescription("A collection of notifications for CDL aggregate defect indications. ")

coCdlDIFlowNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 3, 2, 7)
)
coCdlDIFlowNotifGroup.setObjects(
    ("CISCO-CDL-MIB", "coCdlFromCdlNetFlowDIChange")
)
if mibBuilder.loadTexts:
    coCdlDIFlowNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    coCdlDIFlowNotifGroup.setDescription("A collection of notifications for CDL flow defect indications. ")


# Agent capabilities


# Module compliance

coCdlMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 3, 1, 1)
)
coCdlMIBCompliance.setObjects(
      *(("CISCO-CDL-MIB", "coCdlMIBBaseGroup"),
        ("CISCO-CDL-MIB", "coCdlDIAggMandatoryGroup"),
        ("CISCO-CDL-MIB", "coCdlDIAggNotifGroup"))
)
if mibBuilder.loadTexts:
    coCdlMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    coCdlMIBCompliance.setDescription("The Compliance statement for the Cisco CDL MIB.")

coCdlMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 88, 3, 1, 2)
)
coCdlMIBCompliance2.setObjects(
      *(("CISCO-CDL-MIB", "coCdlMIBBaseGroup"),
        ("CISCO-CDL-MIB", "coCdlDIAggMandatoryGroup"),
        ("CISCO-CDL-MIB", "coCdlDIAggNotifGroup"))
)
if mibBuilder.loadTexts:
    coCdlMIBCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    coCdlMIBCompliance2.setDescription("The Compliance statement for the Cisco CDL MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CDL-MIB",
    **{"CoCdlAggDefectIndStatus": CoCdlAggDefectIndStatus,
       "CoCdlFlowDefectIndStatus": CoCdlFlowDefectIndStatus,
       "CoCdlNodeBehavior": CoCdlNodeBehavior,
       "CoCdlFlowIdentifier": CoCdlFlowIdentifier,
       "ciscoCdlMIB": ciscoCdlMIB,
       "coCdlMIBNotifications": coCdlMIBNotifications,
       "coCdlRxAggDefectIndChange": coCdlRxAggDefectIndChange,
       "coCdlFromCdlNetFlowDIChange": coCdlFromCdlNetFlowDIChange,
       "coCdlMIBObjects": coCdlMIBObjects,
       "coCdlBaseGroup": coCdlBaseGroup,
       "coCdlIntfTable": coCdlIntfTable,
       "coCdlIntfEntry": coCdlIntfEntry,
       "coCdlAdminStatus": coCdlAdminStatus,
       "coCdlForceEndOfHop": coCdlForceEndOfHop,
       "coCdlNodeBehavior": coCdlNodeBehavior,
       "coCdlRxAggDefectIndCurrStatus": coCdlRxAggDefectIndCurrStatus,
       "coCdlRxAggDefectIndLastChange": coCdlRxAggDefectIndLastChange,
       "coCdlTxAggDefectIndCurrStatus": coCdlTxAggDefectIndCurrStatus,
       "coCdlTxAggDefectIndLastChange": coCdlTxAggDefectIndLastChange,
       "coCdlTransmitMaxFlowIdentifier": coCdlTransmitMaxFlowIdentifier,
       "coCdlReceiveMaxFlowIdentifier": coCdlReceiveMaxFlowIdentifier,
       "coCdlRxHeaderCRCError": coCdlRxHeaderCRCError,
       "coCdlRxHeaderCRCErrorOverflow": coCdlRxHeaderCRCErrorOverflow,
       "coCdlHCRxHeaderCRCError": coCdlHCRxHeaderCRCError,
       "coCdlRxInvalidFlowID": coCdlRxInvalidFlowID,
       "coCdlRxInvalidFlowIDOverflow": coCdlRxInvalidFlowIDOverflow,
       "coCdlHCRxInvalidFlowID": coCdlHCRxInvalidFlowID,
       "coCdlRxNonCdlPackets": coCdlRxNonCdlPackets,
       "coCdlRxNonCdlPacketsOverflow": coCdlRxNonCdlPacketsOverflow,
       "coCdlHCRxNonCdlPackets": coCdlHCRxNonCdlPackets,
       "coCdlDefectIndNotifyEnable": coCdlDefectIndNotifyEnable,
       "coCdlDefectIndSetSoakInterval": coCdlDefectIndSetSoakInterval,
       "coCdlDefectIndClearSoakInterval": coCdlDefectIndClearSoakInterval,
       "coCdlDINotifyThrottleInterval": coCdlDINotifyThrottleInterval,
       "coCdlFlowTermGroup": coCdlFlowTermGroup,
       "coCdlFlowTermTable": coCdlFlowTermTable,
       "coCdlFlowTermEntry": coCdlFlowTermEntry,
       "coCdlFromCdlNetFlowIdentifier": coCdlFromCdlNetFlowIdentifier,
       "coCdlToCdlNetFlowIdentifier": coCdlToCdlNetFlowIdentifier,
       "coCdlFromCdlNetFlowDICurrStatus": coCdlFromCdlNetFlowDICurrStatus,
       "coCdlFromCdlNetFlowDILastChange": coCdlFromCdlNetFlowDILastChange,
       "coCdlToCdlNetFlowDICurrStatus": coCdlToCdlNetFlowDICurrStatus,
       "coCdlToCdlNetFlowDILastChange": coCdlToCdlNetFlowDILastChange,
       "coCdlFromCdlNetEthernetCRC": coCdlFromCdlNetEthernetCRC,
       "coCdlFromCdlNetEthernetCRCOvrflw": coCdlFromCdlNetEthernetCRCOvrflw,
       "coCdlFromCdlNetHCEthernetCRC": coCdlFromCdlNetHCEthernetCRC,
       "coCdlMIBConformance": coCdlMIBConformance,
       "coCdlMIBCompliances": coCdlMIBCompliances,
       "coCdlMIBCompliance": coCdlMIBCompliance,
       "coCdlMIBCompliance2": coCdlMIBCompliance2,
       "coCdlMIBGroups": coCdlMIBGroups,
       "coCdlMIBBaseGroup": coCdlMIBBaseGroup,
       "coCdlMIBFlowIdGroup": coCdlMIBFlowIdGroup,
       "coCdlMIBFlowTermGroup": coCdlMIBFlowTermGroup,
       "coCdlDIConfigGroup": coCdlDIConfigGroup,
       "coCdlDIAggMandatoryGroup": coCdlDIAggMandatoryGroup,
       "coCdlDIAggNotifGroup": coCdlDIAggNotifGroup,
       "coCdlDIFlowNotifGroup": coCdlDIFlowNotifGroup,
       "coCdlMIBFlowTerm2Group": coCdlMIBFlowTerm2Group}
)
