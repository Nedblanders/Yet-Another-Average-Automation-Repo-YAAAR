# SNMP MIB module (CISCO-WAN-ATM-CONN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-ATM-CONN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:18:09 2026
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

(ciscoWan,) = mibBuilder.importSymbols(
    "CISCOWAN-SMI",
    "ciscoWan")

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

ciscoWanAtmConnMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 1)
)
if mibBuilder.loadTexts:
    ciscoWanAtmConnMIB.setRevisions(
        ("2003-03-30 00:00",
         "2002-09-18 00:00",
         "2002-03-24 00:00",
         "2001-02-09 00:00",
         "2001-01-03 00:00",
         "2000-11-15 00:00",
         "2000-07-17 00:00",
         "2000-06-19 00:00")
    )
if mibBuilder.loadTexts:
    ciscoWanAtmConnMIB.setLastUpdated("200303300000Z")
if mibBuilder.loadTexts:
    ciscoWanAtmConnMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanAtmConnMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanAtmConnMIB.setDescription("This MIB is used for configuring/provisioning SPVCs on the ATM interfaces. This is used for ATM switch connection management. Terminologies used: GCRA - The Generic Cell Rate Algorithm(GCRA) is used to define comformance with repect to the traffic contract.For each cell arrival, the GCRA determines whether the cell conforms to the traffic contract of the connection. PCR - The Peak Cell Rate(PCR) traffic parameter specifies an upper bound on the rate at which traffic can be submitted on an ATM connection. SCR - Sustained Cell Rate. MBS - Maximum Burst Size. MCR - Minimum Cell Rate is the rate at which the source is always allowed to send. ACR - Allowed Cell Rate is the current rate at which a source is allowed to send. RDF - Rate Decrease Factor controls the decrease in the cell transmission rate CRM - Missing RM-cell count. CRM limits the number of forward RM-cells which may be sent in the absence of received backward RM-cells. CDF - The Cutoff Decrease Factor controls the decrease in ACR assoicated with the CRM. CDVT - Cell Delay Transfer Variation Tolerance CBR - The Constant Bit Rate(CBR) service category is used by connections that request a static amount of bandwidth that is continuously available during the connection lifetime. This amount of bandwidth is characterized by a PCR value. rt-VBR - The real-time Variable Bit Rate(rt-VBR) service category is intended for real-time applications, i.e.,those requiring tightly constrainded delay and delay variation, as would be appropriate for voice and video applications.The rt-VBR connections are characterized in terms of a PCR, SCR and MBS. nrt-VBR - The non-real-time Variable Bit Rate(nrt-VBR) service category is intended for non-real-time applications which have bursty traffic characteristics. The nrt-VBR is characterized in terms of a PCR,SCR and MBS. UBR - The Unspecified Bit Rate(UBR) service category is intended for non-real-time applications,i.e.,those not requiring tightly constrained delay and delay variation. The UBR service does not specify traffic related service gurantees. The UBR service is indicated by use of the Best Effort Indicator in ATM User Cell Rate Information element. ABR - The Available Bit Rate(ABR) is an ATM layer service category for which the limiting ATM layer transfer characteristics provided by the network may change subsequent to connection establishment. CAC - The Connection Admission Control(CAC) function is defined as the set of actions taken by the network at SVC establishment or by network management during PVC establishment in order to determine whether a connection can be progressed or should be rejected. UPC - Usage Parameter Control(UPC) is defined as the set of actions taken by the network to monitor and control traffic. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoAtmServiceCategory(TextualConvention, Integer32):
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
              9,
              10,
              11,
              12)
        )
    )
    namedValues = NamedValues(
        *(("cbr1", 1),
          ("vbr1RT", 2),
          ("vbr2RT", 3),
          ("vbr3RT", 4),
          ("vbr1nRT", 5),
          ("vbr2nRT", 6),
          ("vbr3nRT", 7),
          ("ubr1", 8),
          ("ubr2", 9),
          ("abr", 10),
          ("cbr2", 11),
          ("cbr3", 12))
    )

    if mibBuilder.loadTexts:
        description = "The ATM forum service categories. For sake of backward compatibility with UNI3.1, two CBR service types cbr2 and cbr3 have been added. "
    if mibBuilder.loadTexts:
        reference = "ATM Forum Traffic Management Specification Version 4.0 Section 4.5.4"


class CiscoWanLpbkTypes(TextualConvention, Integer32):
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
        *(("noLpbk", 1),
          ("destructive", 2),
          ("nonDestructive", 3))
    )

    if mibBuilder.loadTexts:
        description = "Defines possible loopback configurations for a connection: noLoopback : no loopback or clear configured loopback destructive : loopback all cells, causing data disruption. nonDestructive: loopback performed using OAM loopback cells. Does not disrupt regular traffic."


class CiscoWanLpbkDir(TextualConvention, Integer32):
    status = "current"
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
        *(("external", 1),
          ("internal", 2),
          ("forward", 3),
          ("reverse", 4))
    )

    if mibBuilder.loadTexts:
        description = "Direction in which looped should be effected: external : loop port traffic back to port. Applicable only for destructive mode. internal : loop switch's egress traffic back to switch. Applicable only for destructive mode. forward : inject OAM loopback cells towards the switching fabric (ingress). Applicable only for non-destructive mode. reverse : inject OAM loopback cells towards the port (egress). Applicable only for non- destructive mode."


class CiscoWanTestStatus(TextualConvention, Integer32):
    status = "current"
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
        *(("noStatus", 1),
          ("lpbkInProgress", 2),
          ("lpbkSuccess", 3),
          ("lpbkAbort", 4),
          ("lpbkTimeOut", 5),
          ("lpbkInEffect", 6))
    )

    if mibBuilder.loadTexts:
        description = "Defines possible loopback test status at an endpoint."


class CiscoWanOperStatus(TextualConvention, Integer32):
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
        *(("operOk", 1),
          ("operFail", 2),
          ("adminDown", 3))
    )

    if mibBuilder.loadTexts:
        description = "Defines operational status of an endpoint"


class CiscoWanNsapAtmAddress(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(20, 20),
    )
    fixed_length = 20

    if mibBuilder.loadTexts:
        description = "ATM address used by the networking entity. The only address type presently supported is NSAP (20 octets)"


class CiscoWanAlarmState(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              4,
              8,
              16,
              32,
              64)
        )
    )
    namedValues = NamedValues(
        *(("ingAisRdi", 1),
          ("egrAisRdi", 2),
          ("conditioned", 4),
          ("interfaceFail", 8),
          ("ccFail", 16),
          ("mismatch", 32),
          ("ingAbitFail", 64))
    )

    if mibBuilder.loadTexts:
        description = "Defines possible alarms at an endpoint: ingAisRdi : Endpoint receiving AIS or RDI cells in ingress direction egrAisRdi : Endpoint receiving AIS or RDI cells in egress direction conditioned : Networking entity has forced the endpoint out of service. This could be attributed to either routing failure or to a maintenance operation initiated by the networking entity. interfaceFail : The interface to which this connection belongs has failed. ccFail : The OAM continuity check between the connection and its peer endpoint has detected a failure. mismatch : connection exists in SM database, but not in the network controller database ingAbitFail : Feeder connection detects A-bit failure in the ingress direction. Each of the alarm conditions is represented as a bit of an integer. Hence a value of zero indicates that there are no alarms."


class CiscoWanXmtState(TextualConvention, Integer32):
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
        *(("normal", 1),
          ("sendingAIS", 2),
          ("sendingRDI", 3))
    )

    if mibBuilder.loadTexts:
        description = "Defines possible transmit states of an endpoint: normal : Endpoint transmitting normal traffic. sendingAIS : Endpoint inhibits regular traffic, sends AIS on egress sendingRDI : Endpoint inhibits regular traffic, sends AIS on egress"


class CiscoWanRcvState(TextualConvention, Integer32):
    status = "current"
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
        *(("normal", 1),
          ("receivingRDI", 2),
          ("receivingAIS", 3),
          ("ccFailure", 4))
    )

    if mibBuilder.loadTexts:
        description = "Defines possible receive states of an endpoint normal : Endpoint receiving normal traffic. receivingAIS : Endpoint receiving AIS, in either ingress/egress receivingRDI : Endpoint receiving RDI, in either ingress/egress ccFailure : Endpoint does not receive OAM CC cells"


class CiscoWanERSConfg(TextualConvention, Integer32):
    status = "current"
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
        *(("none", 1),
          ("enableIngress", 2),
          ("enableEgress", 3),
          ("enableBoth", 4))
    )

    if mibBuilder.loadTexts:
        description = "Defines possible configuration for Explicit Rate Stamping (ERS): None : Disable the ERS on connection enableIngress : Enable ERS in the Ingress direction ONLY enableEgress : Enable ERS in the Engress direction ONLY enableBoth : Enable ERS in both direction"


class CiscoWanVSVDConfg(TextualConvention, Integer32):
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
        *(("vsvdOff", 1),
          ("vsvdOn", 2),
          ("switchDefault", 3))
    )

    if mibBuilder.loadTexts:
        description = "Defines possible VSVD configuration applicable to an endpoint: vsvdOff : Disable VSVD vsvdOn : Enable VSVD switchDefault : Use default settings on switch."


class CiscoWanAisIW(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("e2eAisCapable", 1),
          ("segAisCapable", 2))
    )

    if mibBuilder.loadTexts:
        description = "Defines an SPVC endpoint's AIS capability: e2eAisCapable : Endpoint capable of detecting/generating e2e AIS. segAisCapable : Endpoint capable of detecting/generating seg AIS."


class AbrRateFactors(TextualConvention, Integer32):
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
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16)
        )
    )
    namedValues = NamedValues(
        *(("oneOver32768", 1),
          ("oneOver16384", 2),
          ("oneOver8192", 3),
          ("oneOver4096", 4),
          ("oneOver2048", 5),
          ("oneOver1024", 6),
          ("oneOver512", 7),
          ("oneOver256", 8),
          ("oneOver128", 9),
          ("oneOver64", 10),
          ("oneOver32", 11),
          ("oneOver16", 12),
          ("oneOver8", 13),
          ("oneOver4", 14),
          ("oneOver2", 15),
          ("one", 16))
    )

    if mibBuilder.loadTexts:
        description = "Defines possible rate factors to be used in increasing/decreasing ABR cell rate."


# MIB Managed Objects in the order of their OIDs

_CwConnMibObjects_ObjectIdentity = ObjectIdentity
cwConnMibObjects = _CwConnMibObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1)
)
_CwAtmChanCnfg_ObjectIdentity = ObjectIdentity
cwAtmChanCnfg = _CwAtmChanCnfg_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1)
)
_CwAtmChanCnfgTable_Object = MibTable
cwAtmChanCnfgTable = _CwAtmChanCnfgTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cwAtmChanCnfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cwAtmChanCnfgTable.setDescription("This table contains mandatory endpoint configuration for all SPVC connections.Most of the objects in this table are applicable to all provisioned endpoints for all service categories. The objects cwaChanAbrZZZ however, provide additional configuration information which apply to ABR endpoints only. Routing parameters 'cwaChanCDV', 'cwaChanCTD', 'cwaChanRemoteCDV', 'cwaChanRemoteCTD' and 'cwaChanMaxCost' cannot be set on a slave endpoint(i.e.if 'cwaChanRoutingMastership' is set to 'false').")
_CwAtmChanCnfgEntry_Object = MibTableRow
cwAtmChanCnfgEntry = _CwAtmChanCnfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1)
)
cwAtmChanCnfgEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WAN-ATM-CONN-MIB", "cwaChanVpi"),
    (0, "CISCO-WAN-ATM-CONN-MIB", "cwaChanVci"),
)
if mibBuilder.loadTexts:
    cwAtmChanCnfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwAtmChanCnfgEntry.setDescription("An entry in the cwAtmChanCnfgTable. The each entry corresponds to a connection endpoint identified by interface(ifIndex),Virtual Path Identifier(VPI) and Virtual Channel Identifier(VCI). The ifIndex is for those entries in ifTable identified by ifType values atmVirtual(149) and propAtm(197).")


class _CwaChanVpi_Type(Unsigned32):
    """Custom type cwaChanVpi based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_CwaChanVpi_Type.__name__ = "Unsigned32"
_CwaChanVpi_Object = MibTableColumn
cwaChanVpi = _CwaChanVpi_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 1),
    _CwaChanVpi_Type()
)
cwaChanVpi.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwaChanVpi.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanVpi.setDescription("The VPI value of a VP or VC connection. The cwaChanVpcFlag serves to distinguish if this is a VP/VC connection")


class _CwaChanVci_Type(Unsigned32):
    """Custom type cwaChanVci based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CwaChanVci_Type.__name__ = "Unsigned32"
_CwaChanVci_Object = MibTableColumn
cwaChanVci = _CwaChanVci_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 2),
    _CwaChanVci_Type()
)
cwaChanVci.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwaChanVci.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanVci.setDescription("The VCI value of VC connection. The cwaChanVpcFlag serves to distinguish if this is a VP/VC connection. For a VPC, the VCI is irrelevant and is set to a value of 0")
_CwaChanServiceCategory_Type = CiscoAtmServiceCategory
_CwaChanServiceCategory_Object = MibTableColumn
cwaChanServiceCategory = _CwaChanServiceCategory_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 3),
    _CwaChanServiceCategory_Type()
)
cwaChanServiceCategory.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanServiceCategory.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanServiceCategory.setDescription("This object identifies the service type to which this connection belongs. The service type specified is one among the ATM forum service types and implicitly determines the configuration for GCRA. This Object can be set only during row creation.")
_CwaChanVpcFlag_Type = TruthValue
_CwaChanVpcFlag_Object = MibTableColumn
cwaChanVpcFlag = _CwaChanVpcFlag_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 4),
    _CwaChanVpcFlag_Type()
)
cwaChanVpcFlag.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanVpcFlag.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanVpcFlag.setDescription("This object indentifies if the endpoint is a VP/VC endpoint. For a VPC, this object is set to true(1); For a VCC, this object is set to false(2). This Object can be set only during row creation.")


class _CwaChanIdentifier_Type(Unsigned32):
    """Custom type cwaChanIdentifier based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwaChanIdentifier_Type.__name__ = "Unsigned32"
_CwaChanIdentifier_Object = MibTableColumn
cwaChanIdentifier = _CwaChanIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 5),
    _CwaChanIdentifier_Type()
)
cwaChanIdentifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwaChanIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanIdentifier.setDescription("This number represents a RESOURCE at the switch that has been assigned for this connection (identified by ifIndex, cwaChanVpi and cwaChanVci). An example of this resource could be the LCN/GLCN used by the switch. Another example could be a record number assigned for this connection in a database of records. When a connection gets deleted, this resource gets released into a free pool. When a new endpoint is added (different ifIndex, cwaChanVpi & cwaChanVci), the switch may re-assign this resource. Thus all connections in a switch would have an unique cwaChanIdentifier. Since the number of resources in the switch is a much lesser subset as compared to all possible combinations of ifIndex, vpi and vci, this number serves as a quick reference index between the switch and the NMS. This is especially useful during the configuration upload of connections from the switch to the NMS.")


class _CwaChanUploadCounter_Type(Unsigned32):
    """Custom type cwaChanUploadCounter based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwaChanUploadCounter_Type.__name__ = "Unsigned32"
_CwaChanUploadCounter_Object = MibTableColumn
cwaChanUploadCounter = _CwaChanUploadCounter_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 6),
    _CwaChanUploadCounter_Type()
)
cwaChanUploadCounter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwaChanUploadCounter.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanUploadCounter.setDescription("This counter tracks the number of configuration changes that happen on a specific endpoint (identified by ifIndex, cwaChanVpi, and cwaChanVci). The value of this object is derived from cwChanGlobalTransactionId. For every connection changes (add/delete/modify/up/down), the value of cwChanGlobalTransactionId is incremented and that value is used for this object. This counter is used by the NMS to determine if a connection configuration had been modified and requires an upload.")


class _CwaChanStatsEnable_Type(TruthValue):
    """Custom type cwaChanStatsEnable based on TruthValue"""
    defaultValue = 2


_CwaChanStatsEnable_Type.__name__ = "TruthValue"
_CwaChanStatsEnable_Object = MibTableColumn
cwaChanStatsEnable = _CwaChanStatsEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 7),
    _CwaChanStatsEnable_Type()
)
cwaChanStatsEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanStatsEnable.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanStatsEnable.setDescription("Limits imposed by software or hardware implementations could restrict the amount of statistical data that can be maintained in a physical entity (like a service module card). Hence there could be a need to restrict statistics collection to a smaller subset. This object serves the purpose of enabling/disabling statistics collection on a per connection basis. In implementations which do not have such limitations, this object can be set to true(1) for all connections. When set to true(1), statistics collection is enabled; When set to false(2), stats collection is disabled")


class _CwaChanCCEnable_Type(TruthValue):
    """Custom type cwaChanCCEnable based on TruthValue"""
    defaultValue = 2


_CwaChanCCEnable_Type.__name__ = "TruthValue"
_CwaChanCCEnable_Object = MibTableColumn
cwaChanCCEnable = _CwaChanCCEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 8),
    _CwaChanCCEnable_Type()
)
cwaChanCCEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanCCEnable.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanCCEnable.setDescription("This object serves to enable or disable continuity check(CC) on a connection endpoint. When continuity check is enabled on an endpoint, the endpoint anticipates OAM CC cells from its peer endpoint. OAM CC cells are sent when the peer endpoint does not have traffic cells to send. If the connection is idle and this endpoint has not received OAM CC cells for a period of 3.5 +/- 0.5 seconds, it declares continuity failure. This object serves to administratively control the CC feature. Typical implementations (of this feature) may choose to ignore this control or impose other conditions to actually enable CC cell flow. However, if this object is set to false(2), then this feature should be disabled")


class _CwaChanLocalVpi_Type(Unsigned32):
    """Custom type cwaChanLocalVpi based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_CwaChanLocalVpi_Type.__name__ = "Unsigned32"
_CwaChanLocalVpi_Object = MibTableColumn
cwaChanLocalVpi = _CwaChanLocalVpi_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 9),
    _CwaChanLocalVpi_Type()
)
cwaChanLocalVpi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwaChanLocalVpi.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanLocalVpi.setDescription("This object identifies the internal VPI assigned to a local endpoint, by the switch. The cwaChanLocalVpi, cwaChanLocalVci and the cwaChanLocalNSAPAddr, form a unique identifier for the connection endpoint in the networking domain")


class _CwaChanLocalVci_Type(Unsigned32):
    """Custom type cwaChanLocalVci based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CwaChanLocalVci_Type.__name__ = "Unsigned32"
_CwaChanLocalVci_Object = MibTableColumn
cwaChanLocalVci = _CwaChanLocalVci_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 10),
    _CwaChanLocalVci_Type()
)
cwaChanLocalVci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwaChanLocalVci.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanLocalVci.setDescription("This object identifies the internal VCI assigned to a local endpoint, by the switch. The cwaChanLocalVpi, cwaChanLocalVci and the cwaChanLocalNSAPAddr, form a unique identifier for the connection endpoint in the networking domain")
_CwaChanLocalNSAPAddr_Type = CiscoWanNsapAtmAddress
_CwaChanLocalNSAPAddr_Object = MibTableColumn
cwaChanLocalNSAPAddr = _CwaChanLocalNSAPAddr_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 11),
    _CwaChanLocalNSAPAddr_Type()
)
cwaChanLocalNSAPAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwaChanLocalNSAPAddr.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanLocalNSAPAddr.setDescription("This object identifies the internal NSAP assigned to a local endpoint, by the switch. The cwaChanLocalVpi, cwaChanLocalVci and the cwaChanLocalNSAPAddr, form a unique identifier for the connection endpoint in the networking domain")


class _CwaChanRemoteVpi_Type(Unsigned32):
    """Custom type cwaChanRemoteVpi based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_CwaChanRemoteVpi_Type.__name__ = "Unsigned32"
_CwaChanRemoteVpi_Object = MibTableColumn
cwaChanRemoteVpi = _CwaChanRemoteVpi_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 12),
    _CwaChanRemoteVpi_Type()
)
cwaChanRemoteVpi.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanRemoteVpi.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanRemoteVpi.setDescription("This object identifies the VPI of the peer endpoint. The cwaChanRemoteVpi, cwaChanRemoteVpi and the cwaChanRemoteNSAPAddr, identify the peer endpoint in the networking domain. If the object 'cwaChanP2MP' is set to 'true', this object should not be 'set' and the value of this object, if any, is not meaningful. This Object can be set only during row creation.")


class _CwaChanRemoteVci_Type(Unsigned32):
    """Custom type cwaChanRemoteVci based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CwaChanRemoteVci_Type.__name__ = "Unsigned32"
_CwaChanRemoteVci_Object = MibTableColumn
cwaChanRemoteVci = _CwaChanRemoteVci_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 13),
    _CwaChanRemoteVci_Type()
)
cwaChanRemoteVci.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanRemoteVci.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanRemoteVci.setDescription("This object identifies the VCI of the peer endpoint. The cwaChanRemoteVpi, cwaChanRemoteVpi and the cwaChanRemoteNSAPAddr, identify the peer endpoint in the networking domain. If the object 'cwaChanP2MP' is set to 'true', this object should not be 'set' and the value of this object, if any, is not meaningful. This Object can be set only during row creation.")
_CwaChanRemoteNSAPAddr_Type = CiscoWanNsapAtmAddress
_CwaChanRemoteNSAPAddr_Object = MibTableColumn
cwaChanRemoteNSAPAddr = _CwaChanRemoteNSAPAddr_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 14),
    _CwaChanRemoteNSAPAddr_Type()
)
cwaChanRemoteNSAPAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanRemoteNSAPAddr.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanRemoteNSAPAddr.setDescription("This object identifies the NSAP of the peer endpoint. The cwaChanRemoteVpi, cwaChanRemoteVpi and the cwaChanRemoteNSAPAddr, identify the peer endpoint in the networking domain. If the object 'cwaChanP2MP' is set to 'true', this object should not be 'set' and the value of this object, if any, is not meaningful. This Object can be set only during row creation.")


class _CwaChanControllerId_Type(Unsigned32):
    """Custom type cwaChanControllerId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CwaChanControllerId_Type.__name__ = "Unsigned32"
_CwaChanControllerId_Object = MibTableColumn
cwaChanControllerId = _CwaChanControllerId_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 15),
    _CwaChanControllerId_Type()
)
cwaChanControllerId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanControllerId.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanControllerId.setDescription("This object serves to associate an endpoint with a specific controller. Usually resource partitioning makes the association between a controller and a range of vpi-vci. There could be switches where hard partitioning of vpi-vci may not be implemented, in which case this object serves to tie a specific vpi-vci to a controller. This object can not be modified after the row is created.")


class _CwaChanRoutingMastership_Type(TruthValue):
    """Custom type cwaChanRoutingMastership based on TruthValue"""
    defaultValue = 2


_CwaChanRoutingMastership_Type.__name__ = "TruthValue"
_CwaChanRoutingMastership_Object = MibTableColumn
cwaChanRoutingMastership = _CwaChanRoutingMastership_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 16),
    _CwaChanRoutingMastership_Type()
)
cwaChanRoutingMastership.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanRoutingMastership.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanRoutingMastership.setDescription("This object, if set to true(1) identifies that this endpoint as the `master' endpoint of the connection. When set to false(2) this identifies the `slave' endpoint of the connection. The slave endpoint is the called party, while the master endpoint is the calling party in the SPVC call setup. The networking entity initiates routing of a SPVC connection only after a master endpoint is added. Mastership of a SPVC cannot be changed, once provisioned, implying that this object can be set only during row creation.")


class _CwaChanMaxCost_Type(Unsigned32):
    """Custom type cwaChanMaxCost based on Unsigned32"""
    defaultValue = 4294967295

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwaChanMaxCost_Type.__name__ = "Unsigned32"
_CwaChanMaxCost_Object = MibTableColumn
cwaChanMaxCost = _CwaChanMaxCost_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 17),
    _CwaChanMaxCost_Type()
)
cwaChanMaxCost.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanMaxCost.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanMaxCost.setDescription("This object is used by the networking entity to select a route based on administrative weight of possible routes. Administrative weights of links and nodes contained in a path are aggregated and compared against this object. The networking entity prefers a path whose aggregate administrative weight is lesser than the value of this object. Setting this parameter to 0 indicates to the switch that only the best available route should be chosen. If this object is set to a value of 0xFFFFFFFF(4294967295), then switch ignore this metric in making routing decisions. This parameter is not allowed to be set on a slave endpoint. (i.e. if 'cwaChanRoutingMastership' is set to 'false').")


class _CwaChanReroute_Type(TruthValue):
    """Custom type cwaChanReroute based on TruthValue"""
    defaultValue = 2


_CwaChanReroute_Type.__name__ = "TruthValue"
_CwaChanReroute_Object = MibTableColumn
cwaChanReroute = _CwaChanReroute_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 18),
    _CwaChanReroute_Type()
)
cwaChanReroute.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanReroute.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanReroute.setDescription("This is used by the administrator to trigger the re-routing of the connection. * Rerouting takes effect, when this object is set to true(1). When set to false(2), no action is taken. * A get on this object always returns false(2). * When this object is set, no other object other than the RowStatus should be set in the MIB. * Reroute can be triggered only from the master endpoint. Any attempt to trigger reroute from the slave endpoint would result in a failure of the SET operation. ")


class _CwaChanFrameDiscard_Type(TruthValue):
    """Custom type cwaChanFrameDiscard based on TruthValue"""
    defaultValue = 2


_CwaChanFrameDiscard_Type.__name__ = "TruthValue"
_CwaChanFrameDiscard_Object = MibTableColumn
cwaChanFrameDiscard = _CwaChanFrameDiscard_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 19),
    _CwaChanFrameDiscard_Type()
)
cwaChanFrameDiscard.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanFrameDiscard.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanFrameDiscard.setDescription("When set to true(1), enables the frame discard feature for the connection. This is applicable only to the master endpoint (cwaChanRoutingMastership is true) and only for VCC connections.")
_CwaChanOperStatus_Type = CiscoWanOperStatus
_CwaChanOperStatus_Object = MibTableColumn
cwaChanOperStatus = _CwaChanOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 20),
    _CwaChanOperStatus_Type()
)
cwaChanOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwaChanOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanOperStatus.setDescription("Reflects operational status of an endpoint. * This object is set to operFail(2), if the connection is not routed or if the endpoint receives AIS/RDI or if there is a CC failure. * If the connection is administratively down, this object would be set to adminDown(3). * For a normal case, this is set to operOk(1)")


class _CwaChanPCR_Type(Unsigned32):
    """Custom type cwaChanPCR based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwaChanPCR_Type.__name__ = "Unsigned32"
_CwaChanPCR_Object = MibTableColumn
cwaChanPCR = _CwaChanPCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 21),
    _CwaChanPCR_Type()
)
cwaChanPCR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanPCR.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanPCR.setUnits("cells per second")
if mibBuilder.loadTexts:
    cwaChanPCR.setDescription("Peak cell rate (PCR) for the direction local -> remote")


class _CwaChanMCR_Type(Unsigned32):
    """Custom type cwaChanMCR based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwaChanMCR_Type.__name__ = "Unsigned32"
_CwaChanMCR_Object = MibTableColumn
cwaChanMCR = _CwaChanMCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 22),
    _CwaChanMCR_Type()
)
cwaChanMCR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanMCR.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanMCR.setUnits("cells per second")
if mibBuilder.loadTexts:
    cwaChanMCR.setDescription("Minimum cell rate (MCR) for the direction local -> remote")


class _CwaChanSCR_Type(Unsigned32):
    """Custom type cwaChanSCR based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwaChanSCR_Type.__name__ = "Unsigned32"
_CwaChanSCR_Object = MibTableColumn
cwaChanSCR = _CwaChanSCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 23),
    _CwaChanSCR_Type()
)
cwaChanSCR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanSCR.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanSCR.setUnits("cells per second")
if mibBuilder.loadTexts:
    cwaChanSCR.setDescription("Sustainable cell rate (SCR) for the direction local -> remote")


class _CwaChanCDV_Type(Unsigned32):
    """Custom type cwaChanCDV based on Unsigned32"""
    defaultValue = 16777215

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_CwaChanCDV_Type.__name__ = "Unsigned32"
_CwaChanCDV_Object = MibTableColumn
cwaChanCDV = _CwaChanCDV_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 24),
    _CwaChanCDV_Type()
)
cwaChanCDV.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanCDV.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanCDV.setUnits("microseconds")
if mibBuilder.loadTexts:
    cwaChanCDV.setDescription("Maximum tolerable cell delay variation in the direction local -> remote. Setting this parameter to 0xFFFFFF(16777215) indicates to the switch that this parameter does not have significance in SPVC call setup. This parameter is not allowed to be set on a slave endpoint. (i.e. if 'cwaChanRoutingMastership' is set to 'false').")


class _CwaChanCTD_Type(Unsigned32):
    """Custom type cwaChanCTD based on Unsigned32"""
    defaultValue = 65535

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CwaChanCTD_Type.__name__ = "Unsigned32"
_CwaChanCTD_Object = MibTableColumn
cwaChanCTD = _CwaChanCTD_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 25),
    _CwaChanCTD_Type()
)
cwaChanCTD.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanCTD.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanCTD.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cwaChanCTD.setDescription("Maximum tolerable network transfer delay in the direction local -> remote. Setting this parameter to 0xFFFF(65535) indicates to the switch that this parameter does not have significance in SPVC call setup. This parameter is not allowed to be set on a slave endpoint. (i.e. if 'cwaChanRoutingMastership' is set to 'false').")


class _CwaChanMBS_Type(Unsigned32):
    """Custom type cwaChanMBS based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 5000000),
    )


_CwaChanMBS_Type.__name__ = "Unsigned32"
_CwaChanMBS_Object = MibTableColumn
cwaChanMBS = _CwaChanMBS_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 26),
    _CwaChanMBS_Type()
)
cwaChanMBS.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanMBS.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanMBS.setUnits("cells")
if mibBuilder.loadTexts:
    cwaChanMBS.setReference("ATM Forum Traffice Management Specification Version 4.0 Annex C")
if mibBuilder.loadTexts:
    cwaChanMBS.setDescription("Maximum Burst Size (MBS) used in the direction local -> remote")


class _CwaChanCDVT_Type(Unsigned32):
    """Custom type cwaChanCDVT based on Unsigned32"""
    defaultValue = 4294967295

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwaChanCDVT_Type.__name__ = "Unsigned32"
_CwaChanCDVT_Object = MibTableColumn
cwaChanCDVT = _CwaChanCDVT_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 27),
    _CwaChanCDVT_Type()
)
cwaChanCDVT.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanCDVT.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanCDVT.setUnits("microseconds")
if mibBuilder.loadTexts:
    cwaChanCDVT.setReference("ATM Forum Traffice Management Specification Version 4.0 Annex C")
if mibBuilder.loadTexts:
    cwaChanCDVT.setDescription("Cell delay variation tolerance(CDVT) used in the direction local -> remote. Setting this parameter to 0xFFFFFFFF(4294967295) indicates to the switch that it may use a default value of CDVT")


class _CwaChanPercentUtil_Type(Unsigned32):
    """Custom type cwaChanPercentUtil based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CwaChanPercentUtil_Type.__name__ = "Unsigned32"
_CwaChanPercentUtil_Object = MibTableColumn
cwaChanPercentUtil = _CwaChanPercentUtil_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 28),
    _CwaChanPercentUtil_Type()
)
cwaChanPercentUtil.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanPercentUtil.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanPercentUtil.setDescription("This factor provides a per connection control for overbooking bandwidth. This is used in conjunction with the VSI interface policy while performing CAC. This is applied for the direction local -> remote")


class _CwaChanRemotePCR_Type(Unsigned32):
    """Custom type cwaChanRemotePCR based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwaChanRemotePCR_Type.__name__ = "Unsigned32"
_CwaChanRemotePCR_Object = MibTableColumn
cwaChanRemotePCR = _CwaChanRemotePCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 29),
    _CwaChanRemotePCR_Type()
)
cwaChanRemotePCR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanRemotePCR.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanRemotePCR.setUnits("cells per second")
if mibBuilder.loadTexts:
    cwaChanRemotePCR.setDescription("Peak cell rate (PCR) for the direction remote -> local. If the object 'cwaChanP2MP' is set to 'true', this object should not be 'set' and the value of this object, if any, is not meaningful.")


class _CwaChanRemoteMCR_Type(Unsigned32):
    """Custom type cwaChanRemoteMCR based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwaChanRemoteMCR_Type.__name__ = "Unsigned32"
_CwaChanRemoteMCR_Object = MibTableColumn
cwaChanRemoteMCR = _CwaChanRemoteMCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 30),
    _CwaChanRemoteMCR_Type()
)
cwaChanRemoteMCR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanRemoteMCR.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanRemoteMCR.setUnits("cells per second")
if mibBuilder.loadTexts:
    cwaChanRemoteMCR.setDescription("Minimum cell rate for the direction remote -> local")


class _CwaChanRemoteSCR_Type(Unsigned32):
    """Custom type cwaChanRemoteSCR based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwaChanRemoteSCR_Type.__name__ = "Unsigned32"
_CwaChanRemoteSCR_Object = MibTableColumn
cwaChanRemoteSCR = _CwaChanRemoteSCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 31),
    _CwaChanRemoteSCR_Type()
)
cwaChanRemoteSCR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanRemoteSCR.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanRemoteSCR.setUnits("cells per second")
if mibBuilder.loadTexts:
    cwaChanRemoteSCR.setDescription("Sustainable cell rate for the direction remote -> local")


class _CwaChanRemoteCDV_Type(Unsigned32):
    """Custom type cwaChanRemoteCDV based on Unsigned32"""
    defaultValue = 16777215

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_CwaChanRemoteCDV_Type.__name__ = "Unsigned32"
_CwaChanRemoteCDV_Object = MibTableColumn
cwaChanRemoteCDV = _CwaChanRemoteCDV_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 32),
    _CwaChanRemoteCDV_Type()
)
cwaChanRemoteCDV.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanRemoteCDV.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanRemoteCDV.setUnits("microseconds")
if mibBuilder.loadTexts:
    cwaChanRemoteCDV.setDescription("Maximum tolerable cell delay variation for the direction remote -> local. Setting this parameter to 0xFFFFFF(16777215) indicates to the switch that this parameter does not have significance in SPVC call setup. This parameter is not allowed to be set on a slave endpoint. (i.e. if 'cwaChanRoutingMastership' is set to 'false').")


class _CwaChanRemoteCTD_Type(Unsigned32):
    """Custom type cwaChanRemoteCTD based on Unsigned32"""
    defaultValue = 65535

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CwaChanRemoteCTD_Type.__name__ = "Unsigned32"
_CwaChanRemoteCTD_Object = MibTableColumn
cwaChanRemoteCTD = _CwaChanRemoteCTD_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 33),
    _CwaChanRemoteCTD_Type()
)
cwaChanRemoteCTD.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanRemoteCTD.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanRemoteCTD.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cwaChanRemoteCTD.setDescription("Maximum tolerable network transfer delay in the direction direction remote -> local. Setting this parameter to 0xFFFF(65535) indicates to the switch that this parameter does not have significance in SPVC call setup. This parameter is not allowed to be set on a slave endpoint. (i.e. if 'cwaChanRoutingMastership' is set to 'false'). If the object 'cwaChanP2MP' is set to 'true', this object should not be 'set' and the value of this object, if any, is not meaningful.")


class _CwaChanRemoteMBS_Type(Unsigned32):
    """Custom type cwaChanRemoteMBS based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 5000000),
    )


_CwaChanRemoteMBS_Type.__name__ = "Unsigned32"
_CwaChanRemoteMBS_Object = MibTableColumn
cwaChanRemoteMBS = _CwaChanRemoteMBS_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 34),
    _CwaChanRemoteMBS_Type()
)
cwaChanRemoteMBS.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanRemoteMBS.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanRemoteMBS.setUnits("cells")
if mibBuilder.loadTexts:
    cwaChanRemoteMBS.setReference("ATM Forum Traffice Management Specification Version 4.0 Annex C.")
if mibBuilder.loadTexts:
    cwaChanRemoteMBS.setDescription("Maximum Burst Size (MBS) used in the direction remote -> local. If the object 'cwaChanP2MP' is set to 'true', this object should not be 'set' and the value of this object, if any, is not meaningful.")


class _CwaChanRemoteCDVT_Type(Unsigned32):
    """Custom type cwaChanRemoteCDVT based on Unsigned32"""
    defaultValue = 4294967295

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwaChanRemoteCDVT_Type.__name__ = "Unsigned32"
_CwaChanRemoteCDVT_Object = MibTableColumn
cwaChanRemoteCDVT = _CwaChanRemoteCDVT_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 35),
    _CwaChanRemoteCDVT_Type()
)
cwaChanRemoteCDVT.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanRemoteCDVT.setStatus("deprecated")
if mibBuilder.loadTexts:
    cwaChanRemoteCDVT.setUnits("cells")
if mibBuilder.loadTexts:
    cwaChanRemoteCDVT.setReference("ATM Forum Traffice Management Specification Version 4.0 Annex C")
if mibBuilder.loadTexts:
    cwaChanRemoteCDVT.setDescription("Cell delay variation tolerance(CDVT) used in the direction remote -> local. Setting this parameter to 0xFFFFFFFF(4294967295) indicates to the switch that it may use a default value of CDVT. If the object 'cwaChanP2MP' is set to 'true', this object should not be 'set' and the value of this object, if any, is not meaningful.")


class _CwaChanRemotePercentUtil_Type(Unsigned32):
    """Custom type cwaChanRemotePercentUtil based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CwaChanRemotePercentUtil_Type.__name__ = "Unsigned32"
_CwaChanRemotePercentUtil_Object = MibTableColumn
cwaChanRemotePercentUtil = _CwaChanRemotePercentUtil_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 36),
    _CwaChanRemotePercentUtil_Type()
)
cwaChanRemotePercentUtil.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanRemotePercentUtil.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanRemotePercentUtil.setDescription("This factor provides a per connection control for overbooking bandwidth. This is used in conjunction with the VSI interface policy while performing CAC. This is applied for the direction remote -> local. If the object 'cwaChanP2MP' is set to 'true', this object should not be 'set' and the value of this object, if any, is not meaningful.")


class _CwaChanAbrICR_Type(Unsigned32):
    """Custom type cwaChanAbrICR based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwaChanAbrICR_Type.__name__ = "Unsigned32"
_CwaChanAbrICR_Object = MibTableColumn
cwaChanAbrICR = _CwaChanAbrICR_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 37),
    _CwaChanAbrICR_Type()
)
cwaChanAbrICR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanAbrICR.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanAbrICR.setUnits("cells/sec")
if mibBuilder.loadTexts:
    cwaChanAbrICR.setReference("ATM Forum Traffic Management Specification Version 4.0 Section 5.10.2")
if mibBuilder.loadTexts:
    cwaChanAbrICR.setDescription("Initial cell rate: Rate at which a source should send initially after an idle period. The value must not be larger than the PCR")


class _CwaChanAbrADTF_Type(Unsigned32):
    """Custom type cwaChanAbrADTF based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1023),
    )


_CwaChanAbrADTF_Type.__name__ = "Unsigned32"
_CwaChanAbrADTF_Object = MibTableColumn
cwaChanAbrADTF = _CwaChanAbrADTF_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 38),
    _CwaChanAbrADTF_Type()
)
cwaChanAbrADTF.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanAbrADTF.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanAbrADTF.setUnits("10 milliseconds")
if mibBuilder.loadTexts:
    cwaChanAbrADTF.setReference("ATM Forum Traffic Management Specification Version 4.0 Section 5.10.2")
if mibBuilder.loadTexts:
    cwaChanAbrADTF.setDescription("ACR Decrease Time Factor. This is the time permitted between sending RM-cells (Resource Mangement Cells) before the rate is decreased to ICR (Initial Cell Rate).")
_CwaChanAbrRDF_Type = AbrRateFactors
_CwaChanAbrRDF_Object = MibTableColumn
cwaChanAbrRDF = _CwaChanAbrRDF_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 39),
    _CwaChanAbrRDF_Type()
)
cwaChanAbrRDF.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanAbrRDF.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanAbrRDF.setReference("ATM Forum Traffic Management Specification Version 4.0 Section 5.10.2")
if mibBuilder.loadTexts:
    cwaChanAbrRDF.setDescription("Rate Decrease Factor: Controls the rate decrease which occurs when backward RM-cells with CI=1 are received. Larger values lead to faster rate decrease. This factor is applied at both the local and remote endpoints, thus making the loop control symmetrical. Backward RM cells at the local endpoint correspond to RM cells received in the remote->local direction. Backward RM cells at the remote endpoint correspond to RM cells received in the local->remote direction.")
_CwaChanAbrRIF_Type = AbrRateFactors
_CwaChanAbrRIF_Object = MibTableColumn
cwaChanAbrRIF = _CwaChanAbrRIF_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 40),
    _CwaChanAbrRIF_Type()
)
cwaChanAbrRIF.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanAbrRIF.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanAbrRIF.setReference("ATM Forum Traffic Management Specification Version 4.0 Section 5.10.2")
if mibBuilder.loadTexts:
    cwaChanAbrRIF.setDescription("Rate Increase Factor: Controls the rate increase which occurs when a backward RM-cell is received with CI=0 and NI=0. Larger values lead to faster rate increase This factor is applied at both the local and remote endpoints, thus making the loop control symmetrical. Backward RM cells at the local endpoint correspond to RM cells received in the remote->local direction. Backward RM cells at the remote endpoint correspond to RM cells received in the local->remote direction.")


class _CwaChanAbrNRM_Type(Integer32):
    """Custom type cwaChanAbrNRM based on Integer32"""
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
        *(("nrm2", 1),
          ("nrm4", 2),
          ("nrm8", 3),
          ("nrm16", 4),
          ("nrm32", 5),
          ("nrm64", 6),
          ("nrm128", 7),
          ("nrm256", 8))
    )


_CwaChanAbrNRM_Type.__name__ = "Integer32"
_CwaChanAbrNRM_Object = MibTableColumn
cwaChanAbrNRM = _CwaChanAbrNRM_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 41),
    _CwaChanAbrNRM_Type()
)
cwaChanAbrNRM.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanAbrNRM.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanAbrNRM.setReference("ATM Forum Traffic Management Specification Version 4.0 Section 5.10.2")
if mibBuilder.loadTexts:
    cwaChanAbrNRM.setDescription("Maximum number of cells a source may send for each forward RM-cell")


class _CwaChanAbrTRM_Type(Integer32):
    """Custom type cwaChanAbrTRM based on Integer32"""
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
        *(("trm0point78125", 1),
          ("trm1point5625", 2),
          ("trm3point125", 3),
          ("trm6point25", 4),
          ("trm12point5", 5),
          ("trm25", 6),
          ("trm50", 7),
          ("trm100", 8))
    )


_CwaChanAbrTRM_Type.__name__ = "Integer32"
_CwaChanAbrTRM_Object = MibTableColumn
cwaChanAbrTRM = _CwaChanAbrTRM_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 42),
    _CwaChanAbrTRM_Type()
)
cwaChanAbrTRM.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanAbrTRM.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanAbrTRM.setReference("ATM Forum Traffic Management Specification Version 4.0 Section 5.10.2")
if mibBuilder.loadTexts:
    cwaChanAbrTRM.setDescription("Upper bound on the time between forward RM-cells for an active source (in milliseconds)")


class _CwaChanAbrCDF_Type(Integer32):
    """Custom type cwaChanAbrCDF based on Integer32"""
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
        *(("cdf0", 1),
          ("cdfOneOver64", 2),
          ("cdfOneOver32", 3),
          ("cdfOneOver16", 4),
          ("cdfOneOver8", 5),
          ("cdfOneOver4", 6),
          ("cdfOneOver2", 7),
          ("cdfOne", 8))
    )


_CwaChanAbrCDF_Type.__name__ = "Integer32"
_CwaChanAbrCDF_Object = MibTableColumn
cwaChanAbrCDF = _CwaChanAbrCDF_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 43),
    _CwaChanAbrCDF_Type()
)
cwaChanAbrCDF.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanAbrCDF.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanAbrCDF.setReference("ATM Forum Traffic Management Specification Version 4.0 Section 5.10.2")
if mibBuilder.loadTexts:
    cwaChanAbrCDF.setDescription("Cutoff Decrease Factor: Controls the rate decrease associated with lost or delayed backward RM cells. Larger values result in faster rate decrease")


class _CwaChanAbrFRTT_Type(Unsigned32):
    """Custom type cwaChanAbrFRTT based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16700000),
    )


_CwaChanAbrFRTT_Type.__name__ = "Unsigned32"
_CwaChanAbrFRTT_Object = MibTableColumn
cwaChanAbrFRTT = _CwaChanAbrFRTT_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 44),
    _CwaChanAbrFRTT_Type()
)
cwaChanAbrFRTT.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanAbrFRTT.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanAbrFRTT.setUnits("microseconds")
if mibBuilder.loadTexts:
    cwaChanAbrFRTT.setReference("ATM Forum Traffic Management Specification Version 4.0 Section 5.10.2")
if mibBuilder.loadTexts:
    cwaChanAbrFRTT.setDescription("Fixed round trip time: Sum of the fixed propagation delays from the source to a destination network.")


class _CwaChanAbrTBE_Type(Unsigned32):
    """Custom type cwaChanAbrTBE based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_CwaChanAbrTBE_Type.__name__ = "Unsigned32"
_CwaChanAbrTBE_Object = MibTableColumn
cwaChanAbrTBE = _CwaChanAbrTBE_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 45),
    _CwaChanAbrTBE_Type()
)
cwaChanAbrTBE.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanAbrTBE.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanAbrTBE.setReference("ATM Forum Traffic Management Specification Version 4.0 Section 5.10.2")
if mibBuilder.loadTexts:
    cwaChanAbrTBE.setDescription("Transient Buffer Exposure. This is a negotiated number of cells that the network would like to limit the source to sending during startup periods, before the first RM-cell returns")


class _CwaChanAbrERS_Type(CiscoWanERSConfg):
    """Custom type cwaChanAbrERS based on CiscoWanERSConfg"""
    defaultValue = 1


_CwaChanAbrERS_Type.__name__ = "CiscoWanERSConfg"
_CwaChanAbrERS_Object = MibTableColumn
cwaChanAbrERS = _CwaChanAbrERS_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 46),
    _CwaChanAbrERS_Type()
)
cwaChanAbrERS.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanAbrERS.setStatus("deprecated")
if mibBuilder.loadTexts:
    cwaChanAbrERS.setDescription("Configuration of an endpoint for Explicit Rate Stamping. Refer the Textual convention for possible values")


class _CwaChanAbrVSVDEnable_Type(TruthValue):
    """Custom type cwaChanAbrVSVDEnable based on TruthValue"""
    defaultValue = 2


_CwaChanAbrVSVDEnable_Type.__name__ = "TruthValue"
_CwaChanAbrVSVDEnable_Object = MibTableColumn
cwaChanAbrVSVDEnable = _CwaChanAbrVSVDEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 47),
    _CwaChanAbrVSVDEnable_Type()
)
cwaChanAbrVSVDEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanAbrVSVDEnable.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanAbrVSVDEnable.setReference("ATM Forum Traffic Management Specification Version 4.0 Section 5.10.2")
if mibBuilder.loadTexts:
    cwaChanAbrVSVDEnable.setDescription("Abr connections require close loop control to limit the transmission rate, depending on the network bandwidth. Now this close loop can be end to end or between intermediate network segments. When terminating an Abr VPL, the endpoint needs to act like a Virtual Destination to the incoming traffic and generate backward RM cells. While doing this it also needs to act as a virtual source and send forward RM cells to the real destination. This is a feature that can be enabled/disabled under the control of this object. When set to true(1), this feature is enabled; and is disabled when set to false(2)")
_CwaChanRowStatus_Type = RowStatus
_CwaChanRowStatus_Object = MibTableColumn
cwaChanRowStatus = _CwaChanRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 48),
    _CwaChanRowStatus_Type()
)
cwaChanRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanRowStatus.setDescription("This object is used to create, modify or delete an entry in the ciscoWanAtmChanTable. * A row may be created using the 'CreateAndGo' option. When the row is successfully created, the RowStatus would be set to 'active' by the agent. Following mandatory objects need to be specified for the successful creation of the row(for both master and slave endpoints): cwaChanServiceCategory cwaChanVpcFlag cwaChanRoutingMastership Following mandatory objects are needed for creation of master endpoint: cwaChanRemoteVpi cwaChanRemoteVci cwaChanRemoteNSAPAddr * A row may be deleted by setting the RowStatus to 'destroy'. * When there is a need to administratively down the connection, the RowStatus could be set to 'notInService'. When the switch completes the 'down' operation, the value of this object would be 'notInService'. * The connection can be made active again, by setting this object to 'active'. * RowStatus modification from 'notInService' to 'active' or vice-versa will impact only the administrative status of the connection. * Administrative status control is limited to the master endpoint only. The switch would reject any request for administrative state change on the slave endpoint. * Other options such as `CreateAndWait' will not be used.")


class _CwaChanIntAbrVSVD_Type(CiscoWanVSVDConfg):
    """Custom type cwaChanIntAbrVSVD based on CiscoWanVSVDConfg"""
    defaultValue = 3


_CwaChanIntAbrVSVD_Type.__name__ = "CiscoWanVSVDConfg"
_CwaChanIntAbrVSVD_Object = MibTableColumn
cwaChanIntAbrVSVD = _CwaChanIntAbrVSVD_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 49),
    _CwaChanIntAbrVSVD_Type()
)
cwaChanIntAbrVSVD.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanIntAbrVSVD.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanIntAbrVSVD.setReference("ATM Forum Traffic Management Specification Version 4.0 Section 5.10.2")
if mibBuilder.loadTexts:
    cwaChanIntAbrVSVD.setDescription("This object is used for enabling/disabling VSVD internal to a segment i.e the closed loop control is in effect between the two provisioned endpoints of the SPVC.")


class _CwaChanExtAbrVSVD_Type(CiscoWanVSVDConfg):
    """Custom type cwaChanExtAbrVSVD based on CiscoWanVSVDConfg"""
    defaultValue = 3


_CwaChanExtAbrVSVD_Type.__name__ = "CiscoWanVSVDConfg"
_CwaChanExtAbrVSVD_Object = MibTableColumn
cwaChanExtAbrVSVD = _CwaChanExtAbrVSVD_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 50),
    _CwaChanExtAbrVSVD_Type()
)
cwaChanExtAbrVSVD.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanExtAbrVSVD.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanExtAbrVSVD.setReference("ATM Forum Traffic Management Specification Version 4.0 Section 5.10.2")
if mibBuilder.loadTexts:
    cwaChanExtAbrVSVD.setDescription("This object is used for enabling/disabling VSVD external to the segment which hosts the two endpoints of the SPVC i.e the closed loop control will be in effect outside the segment either towards a CPE or towards another segment.")


class _CwaChanAisIWCapability_Type(CiscoWanAisIW):
    """Custom type cwaChanAisIWCapability based on CiscoWanAisIW"""
    defaultValue = 1


_CwaChanAisIWCapability_Type.__name__ = "CiscoWanAisIW"
_CwaChanAisIWCapability_Object = MibTableColumn
cwaChanAisIWCapability = _CwaChanAisIWCapability_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 51),
    _CwaChanAisIWCapability_Type()
)
cwaChanAisIWCapability.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanAisIWCapability.setStatus("deprecated")
if mibBuilder.loadTexts:
    cwaChanAisIWCapability.setDescription("This object is used for achieving OAM inter-operability between switches that cannot generate/detect segment AIS cells. This attribute enables the newer generation of switches to understand the OAM capability of the peer endpoint and accordingly generate/detect seg/e2e AIS as required. The value of this attribute is decided during provisioning time by network management.")


class _CwaChanCLR_Type(Unsigned32):
    """Custom type cwaChanCLR based on Unsigned32"""
    defaultValue = 6

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 15),
    )


_CwaChanCLR_Type.__name__ = "Unsigned32"
_CwaChanCLR_Object = MibTableColumn
cwaChanCLR = _CwaChanCLR_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 52),
    _CwaChanCLR_Type()
)
cwaChanCLR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanCLR.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanCLR.setDescription("Encoded value representing the maximum tolerable cell loss ratio in the direction local -> remote. The actual CLR value is derived as the negative logarithm of this value.")


class _CwaChanRemoteCLR_Type(Unsigned32):
    """Custom type cwaChanRemoteCLR based on Unsigned32"""
    defaultValue = 6

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 15),
    )


_CwaChanRemoteCLR_Type.__name__ = "Unsigned32"
_CwaChanRemoteCLR_Object = MibTableColumn
cwaChanRemoteCLR = _CwaChanRemoteCLR_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 53),
    _CwaChanRemoteCLR_Type()
)
cwaChanRemoteCLR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanRemoteCLR.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanRemoteCLR.setDescription("Encoded value representing the maximum tolerable cell loss ratio in the direction remote -> local. The actual CLR value is derived as the negative logarithm of this value. If the object 'cwaChanP2MP' is set to 'true', this object should not be 'set' and the value of this object, if any, is not meaningful.")


class _CwaChanOamSegEpEnable_Type(Integer32):
    """Custom type cwaChanOamSegEpEnable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("oamSegEp", 1),
          ("nonOamSegEp", 2))
    )


_CwaChanOamSegEpEnable_Type.__name__ = "Integer32"
_CwaChanOamSegEpEnable_Object = MibTableColumn
cwaChanOamSegEpEnable = _CwaChanOamSegEpEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 54),
    _CwaChanOamSegEpEnable_Type()
)
cwaChanOamSegEpEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanOamSegEpEnable.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanOamSegEpEnable.setDescription("This object controls the setting / resetting of the OAM segment endpoint. When set to OamSegEp (1), the SPVC endpoint would terminate all segment OAM FM cells and loopback all OAM segment loopback cells. When set to NonOamSegEp (2), the SPVC endpoint would be configured as a non-endpoint for OAM cells. This means that all OAM FM cells and loopback cells would pass transparently through this endpoint. If this object is not specified during a SET operation, the switch would apply a default configuration maintained for the port.")


class _CwaChanSlaveType_Type(Integer32):
    """Custom type cwaChanSlaveType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("persistentSlave", 1),
          ("nonPersistentSlave", 2))
    )


_CwaChanSlaveType_Type.__name__ = "Integer32"
_CwaChanSlaveType_Object = MibTableColumn
cwaChanSlaveType = _CwaChanSlaveType_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 55),
    _CwaChanSlaveType_Type()
)
cwaChanSlaveType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanSlaveType.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanSlaveType.setDescription("This object indicates whether a master endpoint has a persistent slave or not. A connection with a master and a non-persistent slave is considered a single-ended SPVC. This object is only meaningful when 'cwaChanRoutingMastership' contains the value of 'true(1)'. And this variable must be used with 'cwaChanRoutingMastership' to decide if a connection is single-ended or not. If the object 'cwaChanP2MP' is set to 'true', this object should not be 'set' and the value of this object, if any, is not meaningful.")


class _CwaChanRoutingPriority_Type(Integer32):
    """Custom type cwaChanRoutingPriority based on Integer32"""
    defaultValue = 8

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 15),
    )


_CwaChanRoutingPriority_Type.__name__ = "Integer32"
_CwaChanRoutingPriority_Object = MibTableColumn
cwaChanRoutingPriority = _CwaChanRoutingPriority_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 56),
    _CwaChanRoutingPriority_Type()
)
cwaChanRoutingPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanRoutingPriority.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanRoutingPriority.setDescription("This object is the routing priority of the connection. When adding the connection, a default routing priority of 8 is used if this is not specified. This parameter is not allowed to be set at the slave endpoint(i.e. if 'cwaChanRoutingMastership' is set to 'false(2)'). Any attempt to change the priority at the slave endpoint would result in a failure of the SET operation. A connection tagged with a routing priority of 1 is routed (and derouted) ahead of connections tagged with other priorities.")


class _CwaChanP2MP_Type(TruthValue):
    """Custom type cwaChanP2MP based on TruthValue"""
    defaultValue = 2


_CwaChanP2MP_Type.__name__ = "TruthValue"
_CwaChanP2MP_Object = MibTableColumn
cwaChanP2MP = _CwaChanP2MP_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 57),
    _CwaChanP2MP_Type()
)
cwaChanP2MP.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanP2MP.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanP2MP.setDescription("This is used by the administrator to configure this master endpoint to be the root of a point-to-multipoint connection. When this variable is set to 'true', this master endpoint is the root of a point-to-multipoint connection. The objects 'cwaChanRemoteVpi', 'cwaChanRemoteVci', 'cwaChanRemoteNSAPAddr', 'cwaChanRemotePCR', 'cwaChanRemoteMCR' 'cwaChanRemoteSCR', 'cwaChanRemoteCDV', 'cwaChanRemoteCTD', 'cwaChanRemoteMBS', 'cwaChanRemoteCDVT', 'cwaChanRemotePercentUtil', 'cwaChanRemoteCLR' and 'cwaChanSlaveType' should not be set and the values of these objects are not meaningful. When this variable is set to 'false', this master endpoint is not a root of a point-to-multipoint connection. If the object 'cwaChanPrefRouteId' is non-zero, this object could not be set to true. ")


class _CwaChanPrefRouteId_Type(Integer32):
    """Custom type cwaChanPrefRouteId based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CwaChanPrefRouteId_Type.__name__ = "Integer32"
_CwaChanPrefRouteId_Object = MibTableColumn
cwaChanPrefRouteId = _CwaChanPrefRouteId_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 58),
    _CwaChanPrefRouteId_Type()
)
cwaChanPrefRouteId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanPrefRouteId.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanPrefRouteId.setDescription("This object serves to to associate a preferred route with a connection. The value '0' means no preferred route is associated with this connection. Usage: - If the value of this set to 0, the object cwaChanDirectRoute is automatically set to FALSE by the switch. - The preferred route is defined in cwaPrefRouteConfTable object. If the object 'cwaChanP2MP' is true, this object could not be set to a non-zero value. ")


class _CwaChanDirectRoute_Type(TruthValue):
    """Custom type cwaChanDirectRoute based on TruthValue"""
    defaultValue = 2


_CwaChanDirectRoute_Type.__name__ = "TruthValue"
_CwaChanDirectRoute_Object = MibTableColumn
cwaChanDirectRoute = _CwaChanDirectRoute_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 1, 1, 1, 59),
    _CwaChanDirectRoute_Type()
)
cwaChanDirectRoute.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaChanDirectRoute.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanDirectRoute.setDescription("This object serves to associate a prefer route as directed route (correspond to the prefer route object cwaChanPrefRouteId). A directed route specifies that the associated preferred route is the only permission route for the connection to take. Should the associated preferred route be unavailable, the connection is failed. The object is not applicable if there is no associated preferred route with the connection.")
_CwAtmChanState_ObjectIdentity = ObjectIdentity
cwAtmChanState = _CwAtmChanState_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 2)
)
_CwAtmChanStateTable_Object = MibTable
cwAtmChanStateTable = _CwAtmChanStateTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cwAtmChanStateTable.setStatus("current")
if mibBuilder.loadTexts:
    cwAtmChanStateTable.setDescription("This table contains channel status information for all ATM connections configured in cwAtmChanCnfgTable.")
_CwAtmChanStateEntry_Object = MibTableRow
cwAtmChanStateEntry = _CwAtmChanStateEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 2, 1, 1)
)
cwAtmChanStateEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WAN-ATM-CONN-MIB", "cwaChanVpi"),
    (0, "CISCO-WAN-ATM-CONN-MIB", "cwaChanVci"),
)
if mibBuilder.loadTexts:
    cwAtmChanStateEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwAtmChanStateEntry.setDescription("An entry in cwAtmChanStateTable.")
_CwaChanAlarmState_Type = CiscoWanAlarmState
_CwaChanAlarmState_Object = MibTableColumn
cwaChanAlarmState = _CwaChanAlarmState_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 2, 1, 1, 1),
    _CwaChanAlarmState_Type()
)
cwaChanAlarmState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwaChanAlarmState.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanAlarmState.setDescription("Defines alarms associated with an endpoint. Refer description in the textual convention.")
_CwaChanEgressXmtState_Type = CiscoWanXmtState
_CwaChanEgressXmtState_Object = MibTableColumn
cwaChanEgressXmtState = _CwaChanEgressXmtState_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 2, 1, 1, 2),
    _CwaChanEgressXmtState_Type()
)
cwaChanEgressXmtState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwaChanEgressXmtState.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanEgressXmtState.setDescription("This is the state of the transmit portion of the endpoint in the egress direction")
_CwaChanEgressRcvState_Type = CiscoWanRcvState
_CwaChanEgressRcvState_Object = MibTableColumn
cwaChanEgressRcvState = _CwaChanEgressRcvState_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 2, 1, 1, 3),
    _CwaChanEgressRcvState_Type()
)
cwaChanEgressRcvState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwaChanEgressRcvState.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanEgressRcvState.setDescription("This is the state of the receive portion of the endpoint in the egress direction")
_CwaChanIngressXmtState_Type = CiscoWanXmtState
_CwaChanIngressXmtState_Object = MibTableColumn
cwaChanIngressXmtState = _CwaChanIngressXmtState_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 2, 1, 1, 4),
    _CwaChanIngressXmtState_Type()
)
cwaChanIngressXmtState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwaChanIngressXmtState.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanIngressXmtState.setDescription("This is the state of the transmit portion of the endpoint in the ingress direction")
_CwaChanIngressRcvState_Type = CiscoWanRcvState
_CwaChanIngressRcvState_Object = MibTableColumn
cwaChanIngressRcvState = _CwaChanIngressRcvState_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 2, 1, 1, 5),
    _CwaChanIngressRcvState_Type()
)
cwaChanIngressRcvState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwaChanIngressRcvState.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanIngressRcvState.setDescription("This is the state of the receive portion of the endpoint in the ingress direction")
_CwAtmChanTest_ObjectIdentity = ObjectIdentity
cwAtmChanTest = _CwAtmChanTest_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 3)
)
_CwAtmChanTestTable_Object = MibTable
cwAtmChanTestTable = _CwAtmChanTestTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cwAtmChanTestTable.setStatus("current")
if mibBuilder.loadTexts:
    cwAtmChanTestTable.setDescription("This table contains configuration information for performing connection diagnostics on ATM Connections and to obtain results after testing")
_CwAtmChanTestEntry_Object = MibTableRow
cwAtmChanTestEntry = _CwAtmChanTestEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 3, 1, 1)
)
cwAtmChanTestEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WAN-ATM-CONN-MIB", "cwaChanVpi"),
    (0, "CISCO-WAN-ATM-CONN-MIB", "cwaChanVci"),
)
if mibBuilder.loadTexts:
    cwAtmChanTestEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwAtmChanTestEntry.setDescription("An entry in cwAtmChanTestTable for each ATM Connection endpoints.")


class _CwaChanTestType_Type(CiscoWanLpbkTypes):
    """Custom type cwaChanTestType based on CiscoWanLpbkTypes"""
    defaultValue = 1


_CwaChanTestType_Type.__name__ = "CiscoWanLpbkTypes"
_CwaChanTestType_Object = MibTableColumn
cwaChanTestType = _CwaChanTestType_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 3, 1, 1, 1),
    _CwaChanTestType_Type()
)
cwaChanTestType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwaChanTestType.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanTestType.setDescription("This object configures an endpoint in loopback: This is a mandatory object. * To configure a destructive loopback, this object needs to be set to destructive (2). The direction in which this destructive loopback needs to be effected, should be specified using the cwaChanTestDir object. To de-configure destructive loopback, this object needs to be set to noLpbk(1). * To configure a non-destructive loopback, this object needs to be set to nonDestructive(3). The direction in which this non-destructive loopback needs to be effected, should be specified using the cwaChanTestDir object. Non-destructive loopback gets de-configured automatically at the switch after a certain timeout. However, if there is a need to abort a non-destructive loopback, a set operation on this object should be performed with a value noLpbk (1). * Attempting to set a channel in loopback, when one is already in progress results in a failure of the set operation (with appropriate error code)")
_CwaChanTestDir_Type = CiscoWanLpbkDir
_CwaChanTestDir_Object = MibTableColumn
cwaChanTestDir = _CwaChanTestDir_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 3, 1, 1, 2),
    _CwaChanTestDir_Type()
)
cwaChanTestDir.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwaChanTestDir.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanTestDir.setDescription("Specifies the direction in which loopback should be effected: This is a mandatory object. * For destructive loopback, this takes values external (1) and internal (2). * For non-destructive loopback, this takes values forward (3) and reverse (4). * When cwaChanTestType is noLpbk (1), this object is ignored.")


class _CwaChanTestIterations_Type(Unsigned32):
    """Custom type cwaChanTestIterations based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CwaChanTestIterations_Type.__name__ = "Unsigned32"
_CwaChanTestIterations_Object = MibTableColumn
cwaChanTestIterations = _CwaChanTestIterations_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 3, 1, 1, 3),
    _CwaChanTestIterations_Type()
)
cwaChanTestIterations.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwaChanTestIterations.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanTestIterations.setDescription("Specifies number of loopback cells to inject. This applies to the non-destructive mode of loopback tests only. Get operation on this object returns the successful number of loopback iterations performed on the endpoint.")


class _CwaChanTestState_Type(CiscoWanTestStatus):
    """Custom type cwaChanTestState based on CiscoWanTestStatus"""
    defaultValue = 1


_CwaChanTestState_Type.__name__ = "CiscoWanTestStatus"
_CwaChanTestState_Object = MibTableColumn
cwaChanTestState = _CwaChanTestState_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 3, 1, 1, 4),
    _CwaChanTestState_Type()
)
cwaChanTestState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwaChanTestState.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanTestState.setDescription("This object reflects the status of the last requested test: * If a loopback had never been effected on an endpoint, this object reads noStatus (1). * If a destructive mode of loopback is configured on an endpoint, this object always reads lpbkInEffect(6). * If a non-destructive mode of loopback is in progress, this reads lpbkInProgress(2). * If a non-destructive mode of loopback has completed successfully, this reads lpbkSuccess(3). * If a non-destructive mode of loopback has aborted, either due to user request or switch's limitation, this reads lpbkAbort (4). * If a non-destructive mode of loopback has failed, this reads lpbkTimeOut(5).")


class _CwaChanTestRoundTripDelay_Type(Unsigned32):
    """Custom type cwaChanTestRoundTripDelay based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100000000),
    )


_CwaChanTestRoundTripDelay_Type.__name__ = "Unsigned32"
_CwaChanTestRoundTripDelay_Object = MibTableColumn
cwaChanTestRoundTripDelay = _CwaChanTestRoundTripDelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 3, 1, 1, 5),
    _CwaChanTestRoundTripDelay_Type()
)
cwaChanTestRoundTripDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwaChanTestRoundTripDelay.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanTestRoundTripDelay.setUnits("microseconds")
if mibBuilder.loadTexts:
    cwaChanTestRoundTripDelay.setDescription("This object is applicable only for non-destructive mode of loopback. It returns the round trip delay measured during the last non-destructive loopback test")
_CwAtmChanInformation_ObjectIdentity = ObjectIdentity
cwAtmChanInformation = _CwAtmChanInformation_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 4)
)
_CwaChanNumVPCsInAlarm_Type = Unsigned32
_CwaChanNumVPCsInAlarm_Object = MibScalar
cwaChanNumVPCsInAlarm = _CwaChanNumVPCsInAlarm_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 4, 1),
    _CwaChanNumVPCsInAlarm_Type()
)
cwaChanNumVPCsInAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwaChanNumVPCsInAlarm.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanNumVPCsInAlarm.setDescription("This object contains the number of VPCs currently in alarm. This object is intended only in traps/notifications.")
_CwaChanNumVCCsInAlarm_Type = Unsigned32
_CwaChanNumVCCsInAlarm_Object = MibScalar
cwaChanNumVCCsInAlarm = _CwaChanNumVCCsInAlarm_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 4, 2),
    _CwaChanNumVCCsInAlarm_Type()
)
cwaChanNumVCCsInAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwaChanNumVCCsInAlarm.setStatus("current")
if mibBuilder.loadTexts:
    cwaChanNumVCCsInAlarm.setDescription("This object contains the number of VCCs currently in alarm. This object is intended only in traps/notifications.")
_CwGlobalChanDataGroup_ObjectIdentity = ObjectIdentity
cwGlobalChanDataGroup = _CwGlobalChanDataGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 5)
)
_CwGlobalChanDataTable_Object = MibTable
cwGlobalChanDataTable = _CwGlobalChanDataTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cwGlobalChanDataTable.setStatus("current")
if mibBuilder.loadTexts:
    cwGlobalChanDataTable.setDescription("This table contains objects that are required for configuration upload. The configuration upload is a mechanism where the configuration(physical or logical information)of a switch is created in a file and that file is uploaded by the NMS application using file transfer method(for example FTP).")
_CwGlobalChanDataEntry_Object = MibTableRow
cwGlobalChanDataEntry = _CwGlobalChanDataEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 5, 1, 1)
)
cwGlobalChanDataEntry.setIndexNames(
    (0, "CISCO-WAN-ATM-CONN-MIB", "cwSlotIndex"),
)
if mibBuilder.loadTexts:
    cwGlobalChanDataEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwGlobalChanDataEntry.setDescription("Entry containing generic information that apply to all provisined connections(ATM/Frame Relay).")


class _CwSlotIndex_Type(Unsigned32):
    """Custom type cwSlotIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 429496729),
    )


_CwSlotIndex_Type.__name__ = "Unsigned32"
_CwSlotIndex_Object = MibTableColumn
cwSlotIndex = _CwSlotIndex_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 5, 1, 1, 1),
    _CwSlotIndex_Type()
)
cwSlotIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwSlotIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwSlotIndex.setDescription("This object's value generally corresponds to the Slot number where the module resides. However, System wide uniqueness is the only true requirement.")


class _CwChanGlobalTransactionId_Type(Unsigned32):
    """Custom type cwChanGlobalTransactionId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwChanGlobalTransactionId_Type.__name__ = "Unsigned32"
_CwChanGlobalTransactionId_Object = MibTableColumn
cwChanGlobalTransactionId = _CwChanGlobalTransactionId_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 1, 5, 1, 1, 2),
    _CwChanGlobalTransactionId_Type()
)
cwChanGlobalTransactionId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwChanGlobalTransactionId.setStatus("current")
if mibBuilder.loadTexts:
    cwChanGlobalTransactionId.setReference("frChanCnfChangeCount in CISCO-WAN-FR-CONN-MIB.my")
if mibBuilder.loadTexts:
    cwChanGlobalTransactionId.setDescription("This reflects the transaction Identifier of the last successful connection configuration on the slot (represented by cwSlotIndex). The value of this object is incremented every time a connection(ATM/Frame Relay) is successfully added, deleted, modified or administratively up/down. The transaction identifier of the each provisioned ATM connection endpoint is represented by cwaChanUploadCounter in the cwaChanCnfgTable. The transcation identifer of the each provisioned Frame Relay connection endpoint is represented by frChanCnfChangeCount in frChanCnfGrpTable.")
_CiscoWanAtmConnMIBConformance_ObjectIdentity = ObjectIdentity
ciscoWanAtmConnMIBConformance = _CiscoWanAtmConnMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 2)
)
_CiscoWanAtmConnMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoWanAtmConnMIBCompliances = _CiscoWanAtmConnMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 2, 1)
)
_CiscoWanAtmConnMIBGroups_ObjectIdentity = ObjectIdentity
ciscoWanAtmConnMIBGroups = _CiscoWanAtmConnMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 2, 2)
)

# Managed Objects groups

ciscoWanAtmConnChanMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 2, 2, 1)
)
ciscoWanAtmConnChanMIBGroup.setObjects(
      *(("CISCO-WAN-ATM-CONN-MIB", "cwaChanServiceCategory"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanVpcFlag"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanStatsEnable"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanCCEnable"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanUploadCounter"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanIdentifier"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanLocalVpi"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanLocalVci"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanLocalNSAPAddr"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteVpi"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteVci"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteNSAPAddr"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanControllerId"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRoutingMastership"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanMaxCost"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanReroute"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanFrameDiscard"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanOperStatus"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanPCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanMCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanSCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanCDV"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanCTD"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanMBS"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanCDVT"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanPercentUtil"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemotePCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteMCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteSCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteCDV"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteCTD"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteMBS"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteCDVT"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemotePercentUtil"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrICR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrADTF"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrRDF"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrRIF"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrNRM"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrTRM"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrCDF"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrFRTT"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrTBE"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrERS"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrVSVDEnable"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRowStatus"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanIntAbrVSVD"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanExtAbrVSVD"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAisIWCapability"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanCLR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteCLR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanTestType"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanTestDir"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanTestIterations"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanTestState"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanTestRoundTripDelay"))
)
if mibBuilder.loadTexts:
    ciscoWanAtmConnChanMIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoWanAtmConnChanMIBGroup.setDescription("Objects related to connection information.")

ciscoWanAtmConnStateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 2, 2, 2)
)
ciscoWanAtmConnStateGroup.setObjects(
      *(("CISCO-WAN-ATM-CONN-MIB", "cwaChanAlarmState"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanEgressXmtState"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanEgressRcvState"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanIngressXmtState"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanIngressRcvState"))
)
if mibBuilder.loadTexts:
    ciscoWanAtmConnStateGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanAtmConnStateGroup.setDescription("Objects related to connection state information.")

ciscoWanAtmConnChan2MIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 2, 2, 3)
)
ciscoWanAtmConnChan2MIBGroup.setObjects(
      *(("CISCO-WAN-ATM-CONN-MIB", "cwaChanServiceCategory"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanVpcFlag"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanStatsEnable"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanCCEnable"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanUploadCounter"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanIdentifier"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanLocalVpi"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanLocalVci"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanLocalNSAPAddr"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteVpi"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteVci"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteNSAPAddr"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanControllerId"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRoutingMastership"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanMaxCost"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanReroute"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanFrameDiscard"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanOperStatus"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanPCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanMCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanSCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanCDV"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanCTD"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanMBS"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanCDVT"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanPercentUtil"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemotePCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteMCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteSCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteCDV"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteCTD"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteMBS"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemotePercentUtil"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrICR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrADTF"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrRDF"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrRIF"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrNRM"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrTRM"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrCDF"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrFRTT"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrTBE"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrERS"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrVSVDEnable"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRowStatus"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanIntAbrVSVD"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanExtAbrVSVD"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAisIWCapability"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanCLR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteCLR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanOamSegEpEnable"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanTestType"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanTestDir"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanTestIterations"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanTestState"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanTestRoundTripDelay"))
)
if mibBuilder.loadTexts:
    ciscoWanAtmConnChan2MIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoWanAtmConnChan2MIBGroup.setDescription("Objects related to connection information.")

ciscoWanAtmConnChan3MIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 2, 2, 4)
)
ciscoWanAtmConnChan3MIBGroup.setObjects(
      *(("CISCO-WAN-ATM-CONN-MIB", "cwaChanServiceCategory"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanVpcFlag"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanStatsEnable"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanCCEnable"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanUploadCounter"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanIdentifier"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanLocalVpi"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanLocalVci"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanLocalNSAPAddr"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteVpi"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteVci"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteNSAPAddr"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanControllerId"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRoutingMastership"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanMaxCost"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanReroute"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanFrameDiscard"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanOperStatus"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanPCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanMCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanSCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanCDV"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanCTD"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanMBS"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanCDVT"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanPercentUtil"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemotePCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteMCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteSCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteCDV"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteCTD"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteMBS"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemotePercentUtil"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrICR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrADTF"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrRDF"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrRIF"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrNRM"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrTRM"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrCDF"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrFRTT"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrTBE"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrVSVDEnable"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRowStatus"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanIntAbrVSVD"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanExtAbrVSVD"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanCLR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteCLR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanOamSegEpEnable"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanSlaveType"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRoutingPriority"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanTestType"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanTestDir"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanTestIterations"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanTestState"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanTestRoundTripDelay"))
)
if mibBuilder.loadTexts:
    ciscoWanAtmConnChan3MIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoWanAtmConnChan3MIBGroup.setDescription("Objects related to connection information.")

ciscoWanAtmInformationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 2, 2, 5)
)
ciscoWanAtmInformationGroup.setObjects(
      *(("CISCO-WAN-ATM-CONN-MIB", "cwaChanNumVPCsInAlarm"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanNumVCCsInAlarm"))
)
if mibBuilder.loadTexts:
    ciscoWanAtmInformationGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanAtmInformationGroup.setDescription("This group contains objects related to the number of VPCs and VCCs in alarm.")

ciscoWanAtmConnChan4MIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 2, 2, 6)
)
ciscoWanAtmConnChan4MIBGroup.setObjects(
      *(("CISCO-WAN-ATM-CONN-MIB", "cwaChanServiceCategory"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanVpcFlag"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanStatsEnable"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanCCEnable"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanUploadCounter"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanIdentifier"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanLocalVpi"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanLocalVci"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanLocalNSAPAddr"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteVpi"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteVci"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteNSAPAddr"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanControllerId"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRoutingMastership"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanMaxCost"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanReroute"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanFrameDiscard"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanOperStatus"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanPCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanMCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanSCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanCDV"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanCTD"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanMBS"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanCDVT"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanPercentUtil"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemotePCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteMCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteSCR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteCDV"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteCTD"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteMBS"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemotePercentUtil"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrICR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrADTF"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrRDF"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrRIF"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrNRM"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrTRM"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrCDF"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrFRTT"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrTBE"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanAbrVSVDEnable"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRowStatus"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanIntAbrVSVD"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanExtAbrVSVD"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanCLR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRemoteCLR"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanOamSegEpEnable"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanSlaveType"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanRoutingPriority"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanP2MP"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanPrefRouteId"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanDirectRoute"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanTestType"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanTestDir"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanTestIterations"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanTestState"),
        ("CISCO-WAN-ATM-CONN-MIB", "cwaChanTestRoundTripDelay"))
)
if mibBuilder.loadTexts:
    ciscoWanAtmConnChan4MIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanAtmConnChan4MIBGroup.setDescription("Objects related to connection information.")

ciscoWanConMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 2, 2, 7)
)
ciscoWanConMIBGroup.setObjects(
    ("CISCO-WAN-ATM-CONN-MIB", "cwChanGlobalTransactionId")
)
if mibBuilder.loadTexts:
    ciscoWanConMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanConMIBGroup.setDescription("The group containing Objects related to connection provision changes.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoWanAtmConnMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 2, 1, 1)
)
ciscoWanAtmConnMIBCompliance.setObjects(
      *(("CISCO-WAN-ATM-CONN-MIB", "ciscoWanAtmConnChanMIBGroup"),
        ("CISCO-WAN-ATM-CONN-MIB", "ciscoWanAtmConnStateGroup"))
)
if mibBuilder.loadTexts:
    ciscoWanAtmConnMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoWanAtmConnMIBCompliance.setDescription("The compliance statement for the Cisco ATM connection management group.")

ciscoWanAtmConnMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 2, 1, 2)
)
ciscoWanAtmConnMIBCompliance2.setObjects(
      *(("CISCO-WAN-ATM-CONN-MIB", "ciscoWanAtmConnChan2MIBGroup"),
        ("CISCO-WAN-ATM-CONN-MIB", "ciscoWanAtmConnStateGroup"))
)
if mibBuilder.loadTexts:
    ciscoWanAtmConnMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoWanAtmConnMIBCompliance2.setDescription("The compliance statement for the Cisco ATM connection management group.")

ciscoWanAtmConnMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 2, 1, 3)
)
ciscoWanAtmConnMIBCompliance3.setObjects(
      *(("CISCO-WAN-ATM-CONN-MIB", "ciscoWanAtmConnChan3MIBGroup"),
        ("CISCO-WAN-ATM-CONN-MIB", "ciscoWanAtmConnStateGroup"),
        ("CISCO-WAN-ATM-CONN-MIB", "ciscoWanAtmInformationGroup"))
)
if mibBuilder.loadTexts:
    ciscoWanAtmConnMIBCompliance3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoWanAtmConnMIBCompliance3.setDescription("The compliance statement for the Cisco ATM connection management group.")

ciscoWanAtmConnMIBCompliance4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 1, 2, 1, 4)
)
ciscoWanAtmConnMIBCompliance4.setObjects(
      *(("CISCO-WAN-ATM-CONN-MIB", "ciscoWanAtmConnChan4MIBGroup"),
        ("CISCO-WAN-ATM-CONN-MIB", "ciscoWanAtmConnStateGroup"),
        ("CISCO-WAN-ATM-CONN-MIB", "ciscoWanAtmInformationGroup"))
)
if mibBuilder.loadTexts:
    ciscoWanAtmConnMIBCompliance4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWanAtmConnMIBCompliance4.setDescription("The compliance statement for the Cisco ATM connection management group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-ATM-CONN-MIB",
    **{"CiscoAtmServiceCategory": CiscoAtmServiceCategory,
       "CiscoWanLpbkTypes": CiscoWanLpbkTypes,
       "CiscoWanLpbkDir": CiscoWanLpbkDir,
       "CiscoWanTestStatus": CiscoWanTestStatus,
       "CiscoWanOperStatus": CiscoWanOperStatus,
       "CiscoWanNsapAtmAddress": CiscoWanNsapAtmAddress,
       "CiscoWanAlarmState": CiscoWanAlarmState,
       "CiscoWanXmtState": CiscoWanXmtState,
       "CiscoWanRcvState": CiscoWanRcvState,
       "CiscoWanERSConfg": CiscoWanERSConfg,
       "CiscoWanVSVDConfg": CiscoWanVSVDConfg,
       "CiscoWanAisIW": CiscoWanAisIW,
       "AbrRateFactors": AbrRateFactors,
       "ciscoWanAtmConnMIB": ciscoWanAtmConnMIB,
       "cwConnMibObjects": cwConnMibObjects,
       "cwAtmChanCnfg": cwAtmChanCnfg,
       "cwAtmChanCnfgTable": cwAtmChanCnfgTable,
       "cwAtmChanCnfgEntry": cwAtmChanCnfgEntry,
       "cwaChanVpi": cwaChanVpi,
       "cwaChanVci": cwaChanVci,
       "cwaChanServiceCategory": cwaChanServiceCategory,
       "cwaChanVpcFlag": cwaChanVpcFlag,
       "cwaChanIdentifier": cwaChanIdentifier,
       "cwaChanUploadCounter": cwaChanUploadCounter,
       "cwaChanStatsEnable": cwaChanStatsEnable,
       "cwaChanCCEnable": cwaChanCCEnable,
       "cwaChanLocalVpi": cwaChanLocalVpi,
       "cwaChanLocalVci": cwaChanLocalVci,
       "cwaChanLocalNSAPAddr": cwaChanLocalNSAPAddr,
       "cwaChanRemoteVpi": cwaChanRemoteVpi,
       "cwaChanRemoteVci": cwaChanRemoteVci,
       "cwaChanRemoteNSAPAddr": cwaChanRemoteNSAPAddr,
       "cwaChanControllerId": cwaChanControllerId,
       "cwaChanRoutingMastership": cwaChanRoutingMastership,
       "cwaChanMaxCost": cwaChanMaxCost,
       "cwaChanReroute": cwaChanReroute,
       "cwaChanFrameDiscard": cwaChanFrameDiscard,
       "cwaChanOperStatus": cwaChanOperStatus,
       "cwaChanPCR": cwaChanPCR,
       "cwaChanMCR": cwaChanMCR,
       "cwaChanSCR": cwaChanSCR,
       "cwaChanCDV": cwaChanCDV,
       "cwaChanCTD": cwaChanCTD,
       "cwaChanMBS": cwaChanMBS,
       "cwaChanCDVT": cwaChanCDVT,
       "cwaChanPercentUtil": cwaChanPercentUtil,
       "cwaChanRemotePCR": cwaChanRemotePCR,
       "cwaChanRemoteMCR": cwaChanRemoteMCR,
       "cwaChanRemoteSCR": cwaChanRemoteSCR,
       "cwaChanRemoteCDV": cwaChanRemoteCDV,
       "cwaChanRemoteCTD": cwaChanRemoteCTD,
       "cwaChanRemoteMBS": cwaChanRemoteMBS,
       "cwaChanRemoteCDVT": cwaChanRemoteCDVT,
       "cwaChanRemotePercentUtil": cwaChanRemotePercentUtil,
       "cwaChanAbrICR": cwaChanAbrICR,
       "cwaChanAbrADTF": cwaChanAbrADTF,
       "cwaChanAbrRDF": cwaChanAbrRDF,
       "cwaChanAbrRIF": cwaChanAbrRIF,
       "cwaChanAbrNRM": cwaChanAbrNRM,
       "cwaChanAbrTRM": cwaChanAbrTRM,
       "cwaChanAbrCDF": cwaChanAbrCDF,
       "cwaChanAbrFRTT": cwaChanAbrFRTT,
       "cwaChanAbrTBE": cwaChanAbrTBE,
       "cwaChanAbrERS": cwaChanAbrERS,
       "cwaChanAbrVSVDEnable": cwaChanAbrVSVDEnable,
       "cwaChanRowStatus": cwaChanRowStatus,
       "cwaChanIntAbrVSVD": cwaChanIntAbrVSVD,
       "cwaChanExtAbrVSVD": cwaChanExtAbrVSVD,
       "cwaChanAisIWCapability": cwaChanAisIWCapability,
       "cwaChanCLR": cwaChanCLR,
       "cwaChanRemoteCLR": cwaChanRemoteCLR,
       "cwaChanOamSegEpEnable": cwaChanOamSegEpEnable,
       "cwaChanSlaveType": cwaChanSlaveType,
       "cwaChanRoutingPriority": cwaChanRoutingPriority,
       "cwaChanP2MP": cwaChanP2MP,
       "cwaChanPrefRouteId": cwaChanPrefRouteId,
       "cwaChanDirectRoute": cwaChanDirectRoute,
       "cwAtmChanState": cwAtmChanState,
       "cwAtmChanStateTable": cwAtmChanStateTable,
       "cwAtmChanStateEntry": cwAtmChanStateEntry,
       "cwaChanAlarmState": cwaChanAlarmState,
       "cwaChanEgressXmtState": cwaChanEgressXmtState,
       "cwaChanEgressRcvState": cwaChanEgressRcvState,
       "cwaChanIngressXmtState": cwaChanIngressXmtState,
       "cwaChanIngressRcvState": cwaChanIngressRcvState,
       "cwAtmChanTest": cwAtmChanTest,
       "cwAtmChanTestTable": cwAtmChanTestTable,
       "cwAtmChanTestEntry": cwAtmChanTestEntry,
       "cwaChanTestType": cwaChanTestType,
       "cwaChanTestDir": cwaChanTestDir,
       "cwaChanTestIterations": cwaChanTestIterations,
       "cwaChanTestState": cwaChanTestState,
       "cwaChanTestRoundTripDelay": cwaChanTestRoundTripDelay,
       "cwAtmChanInformation": cwAtmChanInformation,
       "cwaChanNumVPCsInAlarm": cwaChanNumVPCsInAlarm,
       "cwaChanNumVCCsInAlarm": cwaChanNumVCCsInAlarm,
       "cwGlobalChanDataGroup": cwGlobalChanDataGroup,
       "cwGlobalChanDataTable": cwGlobalChanDataTable,
       "cwGlobalChanDataEntry": cwGlobalChanDataEntry,
       "cwSlotIndex": cwSlotIndex,
       "cwChanGlobalTransactionId": cwChanGlobalTransactionId,
       "ciscoWanAtmConnMIBConformance": ciscoWanAtmConnMIBConformance,
       "ciscoWanAtmConnMIBCompliances": ciscoWanAtmConnMIBCompliances,
       "ciscoWanAtmConnMIBCompliance": ciscoWanAtmConnMIBCompliance,
       "ciscoWanAtmConnMIBCompliance2": ciscoWanAtmConnMIBCompliance2,
       "ciscoWanAtmConnMIBCompliance3": ciscoWanAtmConnMIBCompliance3,
       "ciscoWanAtmConnMIBCompliance4": ciscoWanAtmConnMIBCompliance4,
       "ciscoWanAtmConnMIBGroups": ciscoWanAtmConnMIBGroups,
       "ciscoWanAtmConnChanMIBGroup": ciscoWanAtmConnChanMIBGroup,
       "ciscoWanAtmConnStateGroup": ciscoWanAtmConnStateGroup,
       "ciscoWanAtmConnChan2MIBGroup": ciscoWanAtmConnChan2MIBGroup,
       "ciscoWanAtmConnChan3MIBGroup": ciscoWanAtmConnChan3MIBGroup,
       "ciscoWanAtmInformationGroup": ciscoWanAtmInformationGroup,
       "ciscoWanAtmConnChan4MIBGroup": ciscoWanAtmConnChan4MIBGroup,
       "ciscoWanConMIBGroup": ciscoWanConMIBGroup}
)
