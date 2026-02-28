# SNMP MIB module (CISCO-GGSN-QOS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-GGSN-QOS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:29:44 2026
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

cggsnQosMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 241)
)
if mibBuilder.loadTexts:
    cggsnQosMIB.setRevisions(
        ("2008-12-17 00:00",
         "2006-09-11 00:00",
         "2005-03-21 17:00",
         "2003-11-27 13:00",
         "2002-04-18 14:00",
         "2001-12-06 13:30")
    )
if mibBuilder.loadTexts:
    cggsnQosMIB.setLastUpdated("200812170000Z")
if mibBuilder.loadTexts:
    cggsnQosMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    cggsnQosMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-gprs@cisco.com")
if mibBuilder.loadTexts:
    cggsnQosMIB.setDescription("This MIB module manages the Quality of Service parameters of GGSN in a GPRS system. GGSN is the Gateway GPRS Support Node in the GPRS architecture. It provides interworking of GPRS network with external packet-switched networks - PDNs or other data networks. The following diagram illustrates a simplified GPRS logical architecture with the name of inter-node interface: +---------------------------------------------+ | +======+ a PLMN | | | SGSN | | | +======+ | | | | | Gn | | | | |+====+ +====+ +=====+ +======+ +======+ | +===+ || TE |-R-| MT |-| BSS |-| SGSN |-Gn-| GGSN |-|-Gi-|PDN| |+====+ +====+ +=====+ +======+ +======+ | +===+ | | | | | | +----------------------------------------|----+ Gp | +-----------------------------+ | +====+ +=====+ +======+ | | | MS |---| BSS |---| SGSN | | | +====+ +=====+ +======+ | | | | other PLMN | +-----------------------------+ A PDP Context is an information set maintained by MS and GSNs which describes the mobile wireless service call or session. Three types of QoS mapping method are supported on GGSN: canonical, delay and UMTS. Canonical QoS mapping consists of Best Effort, Normal and Premium QoS classes. Delay QoS mapping consists of four classes: delay1, delay2, delay3 and delay-besteffort. UMTS QoS has the following traffic classes: signalling, conversational, streaming, interactive and background. UMTS QoS is based on differentiated services network model. A QoS Profile is associated with each PDP context which defines multiple attributes like precedence, delay, reliability, peak throughput, mean throughput and traffic class. Based on the precedence, delay and mean throughput an user is classified into different canonical and delay QoS classes . Based on delay, jitter, bandwidth and reliability user is classified into the UMTS traffic classes. In GGSN, the QoS remapping mechanism is that, for uplink traffic, the GGSN remaps the TOS in the user traffic before forwarding the packet to the Gi interface and for downlink traffic, the GGSN will only setup the TOS for the IP header for the Tunnel, not the IP header for user traffic. Traffic from MS to PDN is considered as uplink and the reverse is considered as downlink traffic. Acronyms and terms: APN Access Point Name BSS Base Station System ETSI European Telecommunications Standards Institute DS Differentiated Service DSCP DS Code Point GGSN Gateway GPRS Support Node GPRS General Packet Radio Service GSM Global System for Mobile communication GSN GPRS Support Node G-PDU GTP PDU MS Mobile Station MT Mobile Terminal PDN Packet Data Network PDP Packet Data Protocol PDU Protocol Data Unit PHB Per-hop Behavior PLMN Public Land Mobile Network SGSN Serving GPRS support Node TE Terminal Equipment T-PDU the payload of G-PDU UMTS Universal Mobile Telecommunication System IMS IP Multimedia Subsystem GBR Guaranteed Bit Rate MBR Maximum Bit Rate CAC Call Admission Control QOS Quality Of Service REFERENCE [1] GSM 03.60: Digital cellular telecommunications system (Phase 2+); General Packet Radio Service (GPRS); Service description; Stage 2. V7.1.0 [2] GSM 09.60: Digital cellular telecommunication system (Phase 2+); General Packet Radio Service (GPRS); GPRS Tunnelling Protocol (GTP) across Gn and Gp Interface. V7.3.0 [3] 3GPP; Technical Specification Group Services and System Aspects; QoS Concept and Architecture. 3G TS 23.107 v3.2.0. [4] 3GPP; Technical Specification Group Core Network; General Packet Radio Service(GPRS); GPRS Tunnelling Protocol (GTP) across Gn and Gp Interface (Release 1999). 3G TS 29.060 v3.5.0. [5] 3GPP; Technical Specification Group Services and System Aspects; General Packet Radio Service(GPRS); Service description; Stage 2 (Release 1999) 3G TS 23.060 v3.3.1. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class UmtsQosTrafficClass(TextualConvention, Integer32):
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
        *(("conversational", 1),
          ("streaming", 2),
          ("interactive", 3),
          ("background", 4))
    )

    if mibBuilder.loadTexts:
        description = "A value that represents the UMTS traffic class. conversational(1) This class of traffic sends data at almost constant bitrate (i.e. non-burst traffic), and has low latency and low jitter requirements, For this class of traffic, maximum bit rate is not guaranteed, thus the guaranteed bit rate is only an important parameter to be taken as resource (QoS) requirement. streaming(2) This class also has low latency and low jitter requirements, but not as sensitive as conversational class. interactive(3) This class of traffic is not delay sensitive. Thus guaranteed bit rate is not guaranteed, and only maximum bit rate is limited to ensure that it does not exceed configured maximum bit rate. background(4) This class of traffic is same as interactive class, only requested maximum is limited to ensure it does not exceed configured maximum bit rate. "


# MIB Managed Objects in the order of their OIDs

_CggsnQosMIBObjects_ObjectIdentity = ObjectIdentity
cggsnQosMIBObjects = _CggsnQosMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1)
)
_CggsnQosGeneralConfig_ObjectIdentity = ObjectIdentity
cggsnQosGeneralConfig = _CggsnQosGeneralConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 1)
)


class _CggsnQosMappingMethod_Type(Integer32):
    """Custom type cggsnQosMappingMethod based on Integer32"""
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
        *(("none", 1),
          ("canonical", 2),
          ("delay", 3),
          ("umts", 4))
    )


_CggsnQosMappingMethod_Type.__name__ = "Integer32"
_CggsnQosMappingMethod_Object = MibScalar
cggsnQosMappingMethod = _CggsnQosMappingMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 1, 1),
    _CggsnQosMappingMethod_Type()
)
cggsnQosMappingMethod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cggsnQosMappingMethod.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosMappingMethod.setDescription("This object specifies the type of QoS method (canonical or delay or none (best-effort) or umts) mapped to GPRS QoS. ")
_CggsnQosClassIpTosMapTable_Object = MibTable
cggsnQosClassIpTosMapTable = _CggsnQosClassIpTosMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cggsnQosClassIpTosMapTable.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosClassIpTosMapTable.setDescription("This table represents the mapping for different QoS classes to TOS precedence classes in the IP header. If cggsnQosMappingMethod is set to delay(3), the length of the table is 4 with the following default mapping: delay1 = 3 (flash), delay2 = 2 (immediate), delay3 = 1 (priority), delay_besteffort = 0 (routine). If cggsnQosMappingMethod is set to canonical(2), the length of the table is 3 with the following default mapping: premium = 2 (immediate), normal = 1 (priority), best_effort = 0 (routine). If cggsnQosMappingMethod is set to umts(4) or none(1), the table will be empty.")
_CggsnQosClassIpTosMapEntry_Object = MibTableRow
cggsnQosClassIpTosMapEntry = _CggsnQosClassIpTosMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 1, 2, 1)
)
cggsnQosClassIpTosMapEntry.setIndexNames(
    (0, "CISCO-GGSN-QOS-MIB", "cggsnQosClass"),
)
if mibBuilder.loadTexts:
    cggsnQosClassIpTosMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosClassIpTosMapEntry.setDescription("Entry which denotes mapping of different QoS classes to TOS precedence class and also the number of PDP contexts associated with each QoS Class.")


class _CggsnQosClass_Type(Integer32):
    """Custom type cggsnQosClass based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4),
    )


_CggsnQosClass_Type.__name__ = "Integer32"
_CggsnQosClass_Object = MibTableColumn
cggsnQosClass = _CggsnQosClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 1, 2, 1, 1),
    _CggsnQosClass_Type()
)
cggsnQosClass.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cggsnQosClass.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosClass.setDescription("This object specifies different QoS Classes of either 'canonical' or 'delay' QoS based on the value set to cggsnQosMappingMethod. The following is how the value needs to be interpreted. If cggsnQosMappingMethod is set to delay(3), 1 - delay1, 2 - delay2, 3 - delay3, 4 - delay_best_effort. If cggsnQosMappingMethod is set to canonical(2), 1 - premium, 2 - normal, 3 - best_effort.")


class _CggsnQosMappedIpTos_Type(Integer32):
    """Custom type cggsnQosMappedIpTos based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 5),
    )


_CggsnQosMappedIpTos_Type.__name__ = "Integer32"
_CggsnQosMappedIpTos_Object = MibTableColumn
cggsnQosMappedIpTos = _CggsnQosMappedIpTos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 1, 2, 1, 2),
    _CggsnQosMappedIpTos_Type()
)
cggsnQosMappedIpTos.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cggsnQosMappedIpTos.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosMappedIpTos.setDescription("This object specifies the IP TOS precedence to which cggsnQosClass is mapped. Higher TOS precedence value indicates a higher service priority. The values '6 (internetwork_control)' and '7 (network_control)' of TOS are not used in mapping.")
_CggsnQosCurrentPdps_Type = Gauge32
_CggsnQosCurrentPdps_Object = MibTableColumn
cggsnQosCurrentPdps = _CggsnQosCurrentPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 1, 2, 1, 3),
    _CggsnQosCurrentPdps_Type()
)
cggsnQosCurrentPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cggsnQosCurrentPdps.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosCurrentPdps.setDescription("This object specifies the current number of PDP contexts that have cggsnQosClass.")
_CggsnQosCanonicalQos_ObjectIdentity = ObjectIdentity
cggsnQosCanonicalQos = _CggsnQosCanonicalQos_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 2)
)


class _CggsnQosTotalBandwidthResrc_Type(Unsigned32):
    """Custom type cggsnQosTotalBandwidthResrc based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CggsnQosTotalBandwidthResrc_Type.__name__ = "Unsigned32"
_CggsnQosTotalBandwidthResrc_Object = MibScalar
cggsnQosTotalBandwidthResrc = _CggsnQosTotalBandwidthResrc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 2, 1),
    _CggsnQosTotalBandwidthResrc_Type()
)
cggsnQosTotalBandwidthResrc.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cggsnQosTotalBandwidthResrc.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosTotalBandwidthResrc.setUnits("bits/sec")
if mibBuilder.loadTexts:
    cggsnQosTotalBandwidthResrc.setDescription("The total amount of bandwidth resource on the GGSN, this total depends on various factors like system throughput, memory size, maximum number of PDP contexts supported. A portion of the total resources will be allocated to a user at the PDP context activation time based on the QoS class the user is assigned to. This object can only be retrieved if cggsnQosMappingMethod is set to canonical(2).")
_CggsnQosCurrentUsedBandwidth_Type = Gauge32
_CggsnQosCurrentUsedBandwidth_Object = MibScalar
cggsnQosCurrentUsedBandwidth = _CggsnQosCurrentUsedBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 2, 2),
    _CggsnQosCurrentUsedBandwidth_Type()
)
cggsnQosCurrentUsedBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cggsnQosCurrentUsedBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosCurrentUsedBandwidth.setUnits("bits/sec")
if mibBuilder.loadTexts:
    cggsnQosCurrentUsedBandwidth.setDescription("The current amount of bandwidth resource used on the GGSN. This object can only be retrieved if cggsnQosMappingMethod is set to canonical(2).")


class _CggsnQosPremiumMtDeviationFactor_Type(Unsigned32):
    """Custom type cggsnQosPremiumMtDeviationFactor based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CggsnQosPremiumMtDeviationFactor_Type.__name__ = "Unsigned32"
_CggsnQosPremiumMtDeviationFactor_Object = MibScalar
cggsnQosPremiumMtDeviationFactor = _CggsnQosPremiumMtDeviationFactor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 2, 3),
    _CggsnQosPremiumMtDeviationFactor_Type()
)
cggsnQosPremiumMtDeviationFactor.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cggsnQosPremiumMtDeviationFactor.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosPremiumMtDeviationFactor.setDescription("This object specifies the mean throughput deviation factor that the GGSN uses to calculate the allowable data throughput for Premium QoS. This object can only be retrieved if cggsnQosMappingMethod is set to canonical(2).")


class _CggsnQosBestEffrtBandWidthFactor_Type(Unsigned32):
    """Custom type cggsnQosBestEffrtBandWidthFactor based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4000000),
    )


_CggsnQosBestEffrtBandWidthFactor_Type.__name__ = "Unsigned32"
_CggsnQosBestEffrtBandWidthFactor_Object = MibScalar
cggsnQosBestEffrtBandWidthFactor = _CggsnQosBestEffrtBandWidthFactor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 2, 4),
    _CggsnQosBestEffrtBandWidthFactor_Type()
)
cggsnQosBestEffrtBandWidthFactor.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cggsnQosBestEffrtBandWidthFactor.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosBestEffrtBandWidthFactor.setUnits("bits/sec")
if mibBuilder.loadTexts:
    cggsnQosBestEffrtBandWidthFactor.setDescription("This object specifies the bandwidth factor to be applied to canonical best-effort QoS class. This object can only be retrieved if cggsnQosMappingMethod is set to canonical(2).")
_CggsnQosPremiumMeanThroughput_Type = Gauge32
_CggsnQosPremiumMeanThroughput_Object = MibScalar
cggsnQosPremiumMeanThroughput = _CggsnQosPremiumMeanThroughput_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 2, 5),
    _CggsnQosPremiumMeanThroughput_Type()
)
cggsnQosPremiumMeanThroughput.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cggsnQosPremiumMeanThroughput.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosPremiumMeanThroughput.setUnits("bytes/sec")
if mibBuilder.loadTexts:
    cggsnQosPremiumMeanThroughput.setDescription("The sum of the mean throughput of premium class QOS users on the GSN. This object can only be retrieved if cggsnQosMappingMethod is set to canonical(2).")
_CggsnQosNormalMeanThroughput_Type = Gauge32
_CggsnQosNormalMeanThroughput_Object = MibScalar
cggsnQosNormalMeanThroughput = _CggsnQosNormalMeanThroughput_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 2, 6),
    _CggsnQosNormalMeanThroughput_Type()
)
cggsnQosNormalMeanThroughput.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cggsnQosNormalMeanThroughput.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosNormalMeanThroughput.setUnits("bytes/sec")
if mibBuilder.loadTexts:
    cggsnQosNormalMeanThroughput.setDescription("The sum of the mean throughput of normal class QOS users on the GSN. This object can only be retrieved if cggsnQosMappingMethod is set to canonical(2).")
_CggsnQosBestEffortMeanThroughput_Type = Gauge32
_CggsnQosBestEffortMeanThroughput_Object = MibScalar
cggsnQosBestEffortMeanThroughput = _CggsnQosBestEffortMeanThroughput_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 2, 7),
    _CggsnQosBestEffortMeanThroughput_Type()
)
cggsnQosBestEffortMeanThroughput.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cggsnQosBestEffortMeanThroughput.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosBestEffortMeanThroughput.setUnits("bytes/sec")
if mibBuilder.loadTexts:
    cggsnQosBestEffortMeanThroughput.setDescription("The sum of the mean throughput of best-effort class QOS users on the GSN. This object can only be retrieved if cggsnQosMappingMethod is set to canonical(2).")
_CggsnQosUmtsQos_ObjectIdentity = ObjectIdentity
cggsnQosUmtsQos = _CggsnQosUmtsQos_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3)
)
_CggsnQosTrafficClassPhbTable_Object = MibTable
cggsnQosTrafficClassPhbTable = _CggsnQosTrafficClassPhbTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cggsnQosTrafficClassPhbTable.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosTrafficClassPhbTable.setDescription("This table represents the mapping between a given traffic class and the corresponding DS PHB group. The table has one entry for each possible traffic class type. The table will be empty if the cggsnQosMappingMethod is not set to 'umts'. ")
_CggsnQosTrafficClassPhbEntry_Object = MibTableRow
cggsnQosTrafficClassPhbEntry = _CggsnQosTrafficClassPhbEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 1, 1)
)
cggsnQosTrafficClassPhbEntry.setIndexNames(
    (0, "CISCO-GGSN-QOS-MIB", "cggsnQosUmtsTrafficClass"),
)
if mibBuilder.loadTexts:
    cggsnQosTrafficClassPhbEntry.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosTrafficClassPhbEntry.setDescription("Entry which denotes mapping between a given traffic class and the corresponding DS PHB group and the number of PDP contexts associated with each traffic class. ")


class _CggsnQosUmtsTrafficClass_Type(Integer32):
    """Custom type cggsnQosUmtsTrafficClass based on Integer32"""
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
        *(("signalling", 1),
          ("conversational", 2),
          ("streaming", 3),
          ("interactive", 4),
          ("background", 5))
    )


_CggsnQosUmtsTrafficClass_Type.__name__ = "Integer32"
_CggsnQosUmtsTrafficClass_Object = MibTableColumn
cggsnQosUmtsTrafficClass = _CggsnQosUmtsTrafficClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 1, 1, 1),
    _CggsnQosUmtsTrafficClass_Type()
)
cggsnQosUmtsTrafficClass.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cggsnQosUmtsTrafficClass.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosUmtsTrafficClass.setDescription("This object denotes the UMTS QoS traffic class. UMTS QoS uses this parameter to make assumptions about the traffic source, and determine the maximum bitrate, and guaranteed bitrate for the traffic class when performing admission control. The signalling traffic class only applies to the UMTS signalling messages. ")


class _CggsnQosUmtsDiffServPhbgroup_Type(Integer32):
    """Custom type cggsnQosUmtsDiffServPhbgroup based on Integer32"""
    defaultValue = 7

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
        *(("signallingClass", 1),
          ("efClass", 2),
          ("afClass1", 3),
          ("afClass2", 4),
          ("afClass3", 5),
          ("afClass4", 6),
          ("bestEffort", 7))
    )


_CggsnQosUmtsDiffServPhbgroup_Type.__name__ = "Integer32"
_CggsnQosUmtsDiffServPhbgroup_Object = MibTableColumn
cggsnQosUmtsDiffServPhbgroup = _CggsnQosUmtsDiffServPhbgroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 1, 1, 2),
    _CggsnQosUmtsDiffServPhbgroup_Type()
)
cggsnQosUmtsDiffServPhbgroup.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cggsnQosUmtsDiffServPhbgroup.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosUmtsDiffServPhbgroup.setDescription("This object denotes the PHB which is mapped to the traffic class given by cggsnQosUmtsTrafficClass. DS architecture is based on number of functional elements, one of which is PHB. PHBs specify queuing, queue management and scheduling characteristics that allow a means of allocating buffer and bandwidth resources at each node among the competing traffic streams. The various DS PHBs include: signalling - signallingClass(1) The signalling class PHB is only used for the UMTS signalling messages. This DS PHB does not apply to any other IP data packets. expedited forwarding - efClass(2) The expedited forwarding PHB is used for providing a low loss, low latency, low jitter, assured bandwidth, end-to-end service through the DS domains. Such a service appears to the endpoints like a point-to-point connection, or a virtual leased line. assured forwarding - afClass(3-6) The assured forwarding PHB provides a means for a provider DS domain to offer different levels of delivery assurances for packets received from a customer DS domain. Four assured forwarding classes: afClass1, afClass2, afClass3 and afClass4 are defined, where each AF class is in each DS node allocated a certain amouont of forwarding resoources(buffer space and bandwidth). IP packets are assigned into one or more of these classes, according to the subscribed service. Within each class the packets are marked by a mobile subscriber, or by the provider DS domain, with one of the three possible drop precedence values. In case of congestion, the drop precedence of a packet determines the relative importance of a packet within the class. Packets in one class are forwarded independently of the packets in another class. best effort - bestEffort(7) This is the default PHB. The packets of this aggregate are forwarded on an output link whenever the link is not required to satisfy any other PHB. ")
_CggsnQosUmtsPdps_Type = Gauge32
_CggsnQosUmtsPdps_Object = MibTableColumn
cggsnQosUmtsPdps = _CggsnQosUmtsPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 1, 1, 3),
    _CggsnQosUmtsPdps_Type()
)
cggsnQosUmtsPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cggsnQosUmtsPdps.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosUmtsPdps.setDescription("This object specifies the current number of PDP contexts associated with each traffic class identified by cggsnQosUmtsTrafficClass. ")
_CggsnQosPhbToDscpMapTable_Object = MibTable
cggsnQosPhbToDscpMapTable = _CggsnQosPhbToDscpMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cggsnQosPhbToDscpMapTable.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosPhbToDscpMapTable.setDescription("This table represents the DiffServ Code Point (DSCP) mappings for different types of DiffServ PHB groups. The table has one entry for each possible DS PHB. ")
_CggsnQosPhbToDscpMapEntry_Object = MibTableRow
cggsnQosPhbToDscpMapEntry = _CggsnQosPhbToDscpMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 2, 1)
)
cggsnQosPhbToDscpMapEntry.setIndexNames(
    (0, "CISCO-GGSN-QOS-MIB", "cggsnQosDiffServPhb"),
)
if mibBuilder.loadTexts:
    cggsnQosPhbToDscpMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosPhbToDscpMapEntry.setDescription("Entry which denotes mapping of different DS PHBs to the DSCP. ")


class _CggsnQosDiffServPhb_Type(Integer32):
    """Custom type cggsnQosDiffServPhb based on Integer32"""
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
              15)
        )
    )
    namedValues = NamedValues(
        *(("signallingClass", 1),
          ("efClass", 2),
          ("afClass1Low", 3),
          ("afClass1Medium", 4),
          ("afClass1High", 5),
          ("afClass2Low", 6),
          ("afClass2Medium", 7),
          ("afClass2High", 8),
          ("afClass3Low", 9),
          ("afClass3Medium", 10),
          ("afClass3High", 11),
          ("afClass4Low", 12),
          ("afClass4Medium", 13),
          ("afClass4High", 14),
          ("bestEffort", 15))
    )


_CggsnQosDiffServPhb_Type.__name__ = "Integer32"
_CggsnQosDiffServPhb_Object = MibTableColumn
cggsnQosDiffServPhb = _CggsnQosDiffServPhb_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 2, 1, 1),
    _CggsnQosDiffServPhb_Type()
)
cggsnQosDiffServPhb.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cggsnQosDiffServPhb.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosDiffServPhb.setDescription("This object denotes the various possible values of PHB. It can take up one of the following values: signallingClass(1) - Signalling class efClass(2) - expedited forwarding class afClass1Low(3) - assured forwarding class 1 low drop precedence afClass1Medium(4) - assured forwarding class 1 medium drop precedence afClass1High(5) - assured forwarding class 1 high drop precedence afClass2Low(6) - assured forwarding class 2 low drop precedence afClass2Medium(7) - assured forwarding class 2 medium drop precedence afClass2High(8) - assured forwarding class 2 high drop precedence afClass3Low(9) - assured forwarding class 3 low drop precedence afClass3Medium(10) - assured forwarding class 3 medium drop precedence afClass3High(11) - assured forwarding class 3 high drop precedence afClass4Low(12) - assured forwarding class 4 low drop precedence afClass4Medium(13) - assured forwarding class 4 medium drop precedence afClass4High(14) - assured forwarding class 4 high drop precedence bestEffort(15) - best effort class ")


class _CggsnQosDscp_Type(Integer32):
    """Custom type cggsnQosDscp based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 63),
    )


_CggsnQosDscp_Type.__name__ = "Integer32"
_CggsnQosDscp_Object = MibTableColumn
cggsnQosDscp = _CggsnQosDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 2, 1, 2),
    _CggsnQosDscp_Type()
)
cggsnQosDscp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cggsnQosDscp.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosDscp.setDescription("This object denotes the DSCP for the corresponding PHB defined by cggsnQosDiffServPhb. The values recommended for the various values of cggsnQosDiffServPhb are: signallingClass - '101000' efClass - '101110' afClass1Low - '001010' afClass1Medium - '001100' afClass1High - '001110' afClass2Low - '010010' afClass2Medium - '010100' afClass2High - '010110' afClass3Low - '011010' afClass3Medium - '011100' afClass3High - '011110' afClass4Low - '100010' afClass4Medium - '100100' afClass4High - '100110' bestEffort - '000000' ")


class _CggsnQosUmtsDscpUnmodified_Type(Integer32):
    """Custom type cggsnQosUmtsDscpUnmodified based on Integer32"""
    defaultValue = 4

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
        *(("up", 1),
          ("down", 2),
          ("all", 3),
          ("none", 4))
    )


_CggsnQosUmtsDscpUnmodified_Type.__name__ = "Integer32"
_CggsnQosUmtsDscpUnmodified_Object = MibScalar
cggsnQosUmtsDscpUnmodified = _CggsnQosUmtsDscpUnmodified_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 3),
    _CggsnQosUmtsDscpUnmodified_Type()
)
cggsnQosUmtsDscpUnmodified.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cggsnQosUmtsDscpUnmodified.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosUmtsDscpUnmodified.setDescription("This object defines if the DSCP in the subscriber datagram will be forwarded in the uplink/downlink path with or without modification. The various values that this object can take up are: up(1) - DSCP will not be modified in the uplink path alone down(2) - DSCP will not be modified in downlink path alone all(3) - DSCP will not be modified in both uplink/downlink path none(4) - DSCP will be modified both in uplink and in downlink path ")
_CggsnQosUmtsCac_ObjectIdentity = ObjectIdentity
cggsnQosUmtsCac = _CggsnQosUmtsCac_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4)
)


class _CggsnUmtsQosMapImsSigTrafClass_Type(UmtsQosTrafficClass):
    """Custom type cggsnUmtsQosMapImsSigTrafClass based on UmtsQosTrafficClass"""
    defaultValue = 3


_CggsnUmtsQosMapImsSigTrafClass_Type.__name__ = "UmtsQosTrafficClass"
_CggsnUmtsQosMapImsSigTrafClass_Object = MibScalar
cggsnUmtsQosMapImsSigTrafClass = _CggsnUmtsQosMapImsSigTrafClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 1),
    _CggsnUmtsQosMapImsSigTrafClass_Type()
)
cggsnUmtsQosMapImsSigTrafClass.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cggsnUmtsQosMapImsSigTrafClass.setStatus("deprecated")
if mibBuilder.loadTexts:
    cggsnUmtsQosMapImsSigTrafClass.setDescription("This object is to map the IP Multimedia Subsystem (IMS) signaling traffic to one of UMTS traffic class. Only 'interactive' or 'background' traffic class can be set to this object. If the traffic class is set to 'interactive', then the priority has to be set in cggsnUmtsQosMapImsSigTrafHandPri. This object is deprecated as the IMS is not supported from GGSN release 5.0 onwards.")


class _CggsnUmtsQosMapImsSigTrafHandPri_Type(Integer32):
    """Custom type cggsnUmtsQosMapImsSigTrafHandPri based on Integer32"""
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
        *(("priority1", 1),
          ("priority2", 2),
          ("priority3", 3))
    )


_CggsnUmtsQosMapImsSigTrafHandPri_Type.__name__ = "Integer32"
_CggsnUmtsQosMapImsSigTrafHandPri_Object = MibScalar
cggsnUmtsQosMapImsSigTrafHandPri = _CggsnUmtsQosMapImsSigTrafHandPri_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 2),
    _CggsnUmtsQosMapImsSigTrafHandPri_Type()
)
cggsnUmtsQosMapImsSigTrafHandPri.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cggsnUmtsQosMapImsSigTrafHandPri.setStatus("deprecated")
if mibBuilder.loadTexts:
    cggsnUmtsQosMapImsSigTrafHandPri.setDescription("This object is to set the priority of traffic handling for interactive class. This object can be set only if the traffic class is set to 'interactive' in cggsnUmtsQosMapImsSigTrafClass. This object is deprecated as the IMS is not supported from GGSN release 5.0 onwards.")
_CggsnUmtsQosCacPolicyTable_Object = MibTable
cggsnUmtsQosCacPolicyTable = _CggsnUmtsQosCacPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 3)
)
if mibBuilder.loadTexts:
    cggsnUmtsQosCacPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacPolicyTable.setDescription("Call Admission Control (CAC) is to ensure that network resources are not oversubscribed to protect real-time traffic such as voice (conversational) and video (streaming), etc. Therefore before admitting a new PDP create, call admission control will be performed to ensure there is sufficient resource for the new PDP create request. This table contains policy profiles (containing all the QOS parameter needed for the PDP activation) which can be attached to the one or more APN. The SNMP entity adds a conceptual row to this table when the user configures a policy profile. The SNMP entity deletes a conceptual row from this table when the user removes the policy profile. However, if there is an APN associated with this policy, the conceptual row cannot be deleted. The SNMP entity modifies the conceptual row when the user changes any QOS parameters of the profile. However, if there are existing PDP contexts in the APN which is using this policy, the maximum QOS parameter can only be changed to greater or higher than previous configuration. ")
_CggsnUmtsQosCacPolicyEntry_Object = MibTableRow
cggsnUmtsQosCacPolicyEntry = _CggsnUmtsQosCacPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 3, 1)
)
cggsnUmtsQosCacPolicyEntry.setIndexNames(
    (0, "CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacPolicyName"),
)
if mibBuilder.loadTexts:
    cggsnUmtsQosCacPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacPolicyEntry.setDescription("Each entry in this table contains a set of QOS parameter needed for the PDP activation (policy profile).")


class _CggsnUmtsQosCacPolicyName_Type(SnmpAdminString):
    """Custom type cggsnUmtsQosCacPolicyName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 40),
    )


_CggsnUmtsQosCacPolicyName_Type.__name__ = "SnmpAdminString"
_CggsnUmtsQosCacPolicyName_Object = MibTableColumn
cggsnUmtsQosCacPolicyName = _CggsnUmtsQosCacPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 3, 1, 1),
    _CggsnUmtsQosCacPolicyName_Type()
)
cggsnUmtsQosCacPolicyName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacPolicyName.setDescription("This object is the CAC policy name which will be attached to one or more APN's.")
_CggsnUmtsQosCacRowStatus_Type = RowStatus
_CggsnUmtsQosCacRowStatus_Object = MibTableColumn
cggsnUmtsQosCacRowStatus = _CggsnUmtsQosCacRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 3, 1, 2),
    _CggsnUmtsQosCacRowStatus_Type()
)
cggsnUmtsQosCacRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacRowStatus.setDescription("This object is used to create a new row or delete an existing row in this table. To create a row, set this object to 'createAndGo'. To delete a row, set this object to 'destroy'.")


class _CggsnUmtsQosCacMaxPdp_Type(Unsigned32):
    """Custom type cggsnUmtsQosCacMaxPdp based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CggsnUmtsQosCacMaxPdp_Type.__name__ = "Unsigned32"
_CggsnUmtsQosCacMaxPdp_Object = MibTableColumn
cggsnUmtsQosCacMaxPdp = _CggsnUmtsQosCacMaxPdp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 3, 1, 3),
    _CggsnUmtsQosCacMaxPdp_Type()
)
cggsnUmtsQosCacMaxPdp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacMaxPdp.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacMaxPdp.setDescription("This object defines maximum number of PDPs that can be created. If total number of activated PDPs exceeds the maximum number, the PDP context will be rejected. Value '0' means there is no limit on PDP context creation.")


class _CggsnUmtsQosCacPdpThreshold_Type(Unsigned32):
    """Custom type cggsnUmtsQosCacPdpThreshold based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CggsnUmtsQosCacPdpThreshold_Type.__name__ = "Unsigned32"
_CggsnUmtsQosCacPdpThreshold_Object = MibTableColumn
cggsnUmtsQosCacPdpThreshold = _CggsnUmtsQosCacPdpThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 3, 1, 4),
    _CggsnUmtsQosCacPdpThreshold_Type()
)
cggsnUmtsQosCacPdpThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacPdpThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacPdpThreshold.setDescription("This object defines the threshold value to accept only PDP context with allocation/retention priority 1 when the threshold is reached. This object can be set only when cggsnUmtsQosCacMaxPdp is set to some value and also the this object should have lesser value that cggsnUmtsQosCacMaxPdp. Value '0' means PDP context creation with allocation/retention will not be checked.")
_CggsnUmtsQosCacMaxTrafficClass_Type = UmtsQosTrafficClass
_CggsnUmtsQosCacMaxTrafficClass_Object = MibTableColumn
cggsnUmtsQosCacMaxTrafficClass = _CggsnUmtsQosCacMaxTrafficClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 3, 1, 5),
    _CggsnUmtsQosCacMaxTrafficClass_Type()
)
cggsnUmtsQosCacMaxTrafficClass.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacMaxTrafficClass.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacMaxTrafficClass.setDescription("This object defines the highest traffic class that can be accepted. If the requested traffic class is higher than configured one, the PDP context create request will be rejected. Traffic class can not be downgraded.")


class _CggsnUmtsQosCacMaxTrafHandPrio_Type(Integer32):
    """Custom type cggsnUmtsQosCacMaxTrafHandPrio based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 0),
          ("priority1", 1),
          ("priority2", 2),
          ("priority3", 3))
    )


_CggsnUmtsQosCacMaxTrafHandPrio_Type.__name__ = "Integer32"
_CggsnUmtsQosCacMaxTrafHandPrio_Object = MibTableColumn
cggsnUmtsQosCacMaxTrafHandPrio = _CggsnUmtsQosCacMaxTrafHandPrio_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 3, 1, 6),
    _CggsnUmtsQosCacMaxTrafHandPrio_Type()
)
cggsnUmtsQosCacMaxTrafHandPrio.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacMaxTrafHandPrio.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacMaxTrafHandPrio.setDescription("This object defines the priority for the traffic class set in cggsnUmtsQosCacMaxTrafficClass, but this priority is applicable only for traffic class type 'interactive'. If not set, then any priority will be accepted.")


class _CggsnUmtsQosCacMaxThruPut_Type(Unsigned32):
    """Custom type cggsnUmtsQosCacMaxThruPut based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CggsnUmtsQosCacMaxThruPut_Type.__name__ = "Unsigned32"
_CggsnUmtsQosCacMaxThruPut_Object = MibTableColumn
cggsnUmtsQosCacMaxThruPut = _CggsnUmtsQosCacMaxThruPut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 3, 1, 7),
    _CggsnUmtsQosCacMaxThruPut_Type()
)
cggsnUmtsQosCacMaxThruPut.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacMaxThruPut.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacMaxThruPut.setReference("3GPP; QoS Concept and Architecture. 3G TS 23.107")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacMaxThruPut.setDescription("This object defines highest peak throughput class for R97/98 QoS can be accepted in a particular APN. This is used only for GTP v0 PDP or GTP v1 PDP containing R97/98 QoS. If the requested Peak throughput class is higher than highest number, the request will be either downgrade to the value set, or rejected. If this object is not set, it will be mapped to R99 maximum bit rate rules for determining R99 attributes from R97/98 attributes that is defined in 23.107. The Maximum Bit Rate parameter will be applied. If the value is set to '0', then any throughput will be accepted.")


class _CggsnUmtsQosCacMaxThruPutReject_Type(TruthValue):
    """Custom type cggsnUmtsQosCacMaxThruPutReject based on TruthValue"""
    defaultValue = 2


_CggsnUmtsQosCacMaxThruPutReject_Type.__name__ = "TruthValue"
_CggsnUmtsQosCacMaxThruPutReject_Object = MibTableColumn
cggsnUmtsQosCacMaxThruPutReject = _CggsnUmtsQosCacMaxThruPutReject_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 3, 1, 8),
    _CggsnUmtsQosCacMaxThruPutReject_Type()
)
cggsnUmtsQosCacMaxThruPutReject.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacMaxThruPutReject.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacMaxThruPutReject.setDescription("This object is used for downgrading or PDP to be rejected when cggsnUmtsQosCacMaxThruPut is set. 'true' - Reject the exceeding max throughput traffic. 'false' - Downgrade to the max throughput value set in cggsnUmtsQosCacMaxThruPut This object can be set to 'true', only when cggsnUmtsQosCacMaxThruPut is set to a non-zero value.")


class _CggsnUmtsQosCacMaxDelayClass_Type(Integer32):
    """Custom type cggsnUmtsQosCacMaxDelayClass based on Integer32"""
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
        *(("none", 0),
          ("delayClass1", 1),
          ("delayClass2", 2),
          ("delayClass3", 3),
          ("delayClass4", 4))
    )


_CggsnUmtsQosCacMaxDelayClass_Type.__name__ = "Integer32"
_CggsnUmtsQosCacMaxDelayClass_Object = MibTableColumn
cggsnUmtsQosCacMaxDelayClass = _CggsnUmtsQosCacMaxDelayClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 3, 1, 9),
    _CggsnUmtsQosCacMaxDelayClass_Type()
)
cggsnUmtsQosCacMaxDelayClass.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacMaxDelayClass.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacMaxDelayClass.setReference("3GPP; QoS Concept and Architecture. 3G TS 23.107")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacMaxDelayClass.setDescription("This object defines highest delay class for R97/98 QoS can be accepted in a particular APN. This object is used only for GTP v0 PDP, or GTP v1 PDP containing R97/98 QoS. If Delay class is higher than highest number, the request will be either downgraded to the configured number, or rejected. If this object is not set, the request will be mapped to R99 Interactive or Background traffic class based on the rules for determining R99 attributes from R97/98 attributes that is defined in 23.107. The Highest Traffic Handling Priority will be applied if the class is mapped Interactive traffic class.")


class _CggsnUmtsQosCacMaxDelayClassRej_Type(TruthValue):
    """Custom type cggsnUmtsQosCacMaxDelayClassRej based on TruthValue"""
    defaultValue = 2


_CggsnUmtsQosCacMaxDelayClassRej_Type.__name__ = "TruthValue"
_CggsnUmtsQosCacMaxDelayClassRej_Object = MibTableColumn
cggsnUmtsQosCacMaxDelayClassRej = _CggsnUmtsQosCacMaxDelayClassRej_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 3, 1, 10),
    _CggsnUmtsQosCacMaxDelayClassRej_Type()
)
cggsnUmtsQosCacMaxDelayClassRej.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacMaxDelayClassRej.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacMaxDelayClassRej.setDescription("This object is used for downgrading or PDP to be rejected when cggsnUmtsQosCacMaxDelayClass is set. 'true' - Reject the exceeding max delay class. 'false' - Downgrade to the max delay class value set in cggsnUmtsQosCacMaxDelayClass This object can be set to 'true', only when cggsnUmtsQosCacMaxDelayClass is set to a delay class.")
_CggsnUmtsQosCacTcTable_Object = MibTable
cggsnUmtsQosCacTcTable = _CggsnUmtsQosCacTcTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 4)
)
if mibBuilder.loadTexts:
    cggsnUmtsQosCacTcTable.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacTcTable.setDescription("This table defines Maximum Bit Rate and/or Guaranteed Bit rate that can be allowed for each traffic class in both uplink and downlink directions. For the IMS PDP context, this parameter is taken from authorized QoS obtained from PDF. The SNMP entity creates a conceptual row when the user configures the MBR/GBR for a particular traffic class with either uplink or downlink traffic type and there must be a corresponding conceptual row existing in cggsnUmtsQosCacPolicyTable. The SNMP entity deletes the conceptual row(s), when the user deletes the MBR/GBR configuration or the corresponding conceptual row is deleted from cggsnUmtsQosCacPolicyTable. However, if some PDP context is active in the APN using this policy, then the conceptual row(s) cannot be deleted. The SNMP entity modifies the conceptual row, when the user changes the MBR/GBR value or the optional reject parameter. However, if any PDP context is active in the APN using this policy, then the MBR/GBR value can be changed to higher than the previously configured.")
_CggsnUmtsQosCacTcEntry_Object = MibTableRow
cggsnUmtsQosCacTcEntry = _CggsnUmtsQosCacTcEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 4, 1)
)
cggsnUmtsQosCacTcEntry.setIndexNames(
    (0, "CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacPolicyName"),
    (0, "CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacTcTrafClass"),
    (0, "CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacTcBitRateType"),
    (0, "CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacTcDirection"),
)
if mibBuilder.loadTexts:
    cggsnUmtsQosCacTcEntry.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacTcEntry.setDescription("Entry which has all the details of each traffic class with their MBR/GBR values for uplink/downlink traffic and also the condition for rejecting or downgrading if the requested MBR/GBR exceeds.")
_CggsnUmtsQosCacTcTrafClass_Type = UmtsQosTrafficClass
_CggsnUmtsQosCacTcTrafClass_Object = MibTableColumn
cggsnUmtsQosCacTcTrafClass = _CggsnUmtsQosCacTcTrafClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 4, 1, 1),
    _CggsnUmtsQosCacTcTrafClass_Type()
)
cggsnUmtsQosCacTcTrafClass.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacTcTrafClass.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacTcTrafClass.setDescription("This object specifies the UMTS traffic class for which MBR/GBR in uplink/downlink has to be set. When cggsnUmtsQosCacTcBitRateType is set to 'guaranteed', the values 'conversational' and 'streaming' can only be set to this object.")


class _CggsnUmtsQosCacTcBitRateType_Type(Integer32):
    """Custom type cggsnUmtsQosCacTcBitRateType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("maximum", 1),
          ("guaranteed", 2))
    )


_CggsnUmtsQosCacTcBitRateType_Type.__name__ = "Integer32"
_CggsnUmtsQosCacTcBitRateType_Object = MibTableColumn
cggsnUmtsQosCacTcBitRateType = _CggsnUmtsQosCacTcBitRateType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 4, 1, 2),
    _CggsnUmtsQosCacTcBitRateType_Type()
)
cggsnUmtsQosCacTcBitRateType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacTcBitRateType.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacTcBitRateType.setDescription("This object specifies the type of bit rate applicable for traffic class denoted by cggsnUmtsQosCacTcTrafClass.")


class _CggsnUmtsQosCacTcDirection_Type(Integer32):
    """Custom type cggsnUmtsQosCacTcDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("uplink", 1),
          ("downlink", 2))
    )


_CggsnUmtsQosCacTcDirection_Type.__name__ = "Integer32"
_CggsnUmtsQosCacTcDirection_Object = MibTableColumn
cggsnUmtsQosCacTcDirection = _CggsnUmtsQosCacTcDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 4, 1, 3),
    _CggsnUmtsQosCacTcDirection_Type()
)
cggsnUmtsQosCacTcDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacTcDirection.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacTcDirection.setDescription("This object specifies the direction of traffic.")
_CggsnUmtsQosCacTcRowStatus_Type = RowStatus
_CggsnUmtsQosCacTcRowStatus_Object = MibTableColumn
cggsnUmtsQosCacTcRowStatus = _CggsnUmtsQosCacTcRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 4, 1, 4),
    _CggsnUmtsQosCacTcRowStatus_Type()
)
cggsnUmtsQosCacTcRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacTcRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacTcRowStatus.setDescription("This object is used to create a new row or delete an existing row in this table. To create a row, set this object to 'createAndGo'. cggsnUmtsQosCacTcBitRate is mandatory object for creating a row. To delete a row, set this object to 'destroy'.")


class _CggsnUmtsQosCacTcBitRate_Type(Integer32):
    """Custom type cggsnUmtsQosCacTcBitRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16000),
    )


_CggsnUmtsQosCacTcBitRate_Type.__name__ = "Integer32"
_CggsnUmtsQosCacTcBitRate_Object = MibTableColumn
cggsnUmtsQosCacTcBitRate = _CggsnUmtsQosCacTcBitRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 4, 1, 5),
    _CggsnUmtsQosCacTcBitRate_Type()
)
cggsnUmtsQosCacTcBitRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacTcBitRate.setStatus("deprecated")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacTcBitRate.setUnits("Kbps")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacTcBitRate.setDescription("This object specifies the MBR/GBR allowed for the traffic class defined by cggsnUmtsQosCacTcTrafClass. This object is deprecated and replaced by cggsnUmtsQosCacTcRevBitRate. While retrieving the the value of cggsnUmtsQosCacTcBitRate, the maximum value of 16000 will be returned if the value of cggsnUmtsQosCacTcRevBitRate for the same instance exceeds 16000.")


class _CggsnUmtsQosCacTcReject_Type(TruthValue):
    """Custom type cggsnUmtsQosCacTcReject based on TruthValue"""
    defaultValue = 2


_CggsnUmtsQosCacTcReject_Type.__name__ = "TruthValue"
_CggsnUmtsQosCacTcReject_Object = MibTableColumn
cggsnUmtsQosCacTcReject = _CggsnUmtsQosCacTcReject_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 4, 1, 6),
    _CggsnUmtsQosCacTcReject_Type()
)
cggsnUmtsQosCacTcReject.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacTcReject.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacTcReject.setDescription("This object is to specify whether the requested MBR/GBR be downgraded or PDP to be rejected if the requested MBR/GBR exceeds the value set in cggsnUmtsQosCacTcBitRate. 'true' - The request will be rejected if exceeded. 'false' - The requested MBR will be downgraded if exceeded.")


class _CggsnUmtsQosCacTcRevBitRate_Type(Unsigned32):
    """Custom type cggsnUmtsQosCacTcRevBitRate based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 256000),
    )


_CggsnUmtsQosCacTcRevBitRate_Type.__name__ = "Unsigned32"
_CggsnUmtsQosCacTcRevBitRate_Object = MibTableColumn
cggsnUmtsQosCacTcRevBitRate = _CggsnUmtsQosCacTcRevBitRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 4, 1, 7),
    _CggsnUmtsQosCacTcRevBitRate_Type()
)
cggsnUmtsQosCacTcRevBitRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacTcRevBitRate.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacTcRevBitRate.setUnits("Kbps")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacTcRevBitRate.setDescription("This object specifies the MBR/GBR allowed for the traffic class defined by cggsnUmtsQosCacTcTrafClass.")
_CggsnUmtsQosCacBWPoolTable_Object = MibTable
cggsnUmtsQosCacBWPoolTable = _CggsnUmtsQosCacBWPoolTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 5)
)
if mibBuilder.loadTexts:
    cggsnUmtsQosCacBWPoolTable.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacBWPoolTable.setDescription("This table defines allocation of virtual bandwidth pool for the traffic classes. Basically there are two types of bandwidth pool, Physical & Virtual. Physical bandwidth is the egress interface bandwidth. It is not supported and will not be explained more. Virtual bandwidth is user defined bandwidth. Virtual bandwidth provides an easy and flexible way to implement bandwidth pool for call admission control to avoid physical bandwidth limitations. In contrast to per-interface based physical bandwidth management, Virtual bandwidth management is per-APN based, that is, each APN has its own pool to admit request. To use this type of bandwidth, user needs to make assumption of what interface type and total bandwidth of Gi and Gn in both directions to allocate bandwidth for each class. The SNMP entity creates a conceptual row when the user configures the bandwidth pool with some bandwidth value in the range described in cggsnUmtsQosCacBWPoolBWVal. The SNMP entity deletes the conceptual row, when the user deletes the bandwidth pool. However, if the bandwidth pool is associated with an APN or if bandwidth is currently been utilized, then the conceptual row cannot be deleted. The SNMP entity modifies the conceptual row, when the user changes the bandwidth value. However, if any PDP context is active in the APN using this pool, then the bandwidth value can be changed to higher than the previously configured.")
_CggsnUmtsQosCacBWPoolEntry_Object = MibTableRow
cggsnUmtsQosCacBWPoolEntry = _CggsnUmtsQosCacBWPoolEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 5, 1)
)
cggsnUmtsQosCacBWPoolEntry.setIndexNames(
    (0, "CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacBWPoolName"),
)
if mibBuilder.loadTexts:
    cggsnUmtsQosCacBWPoolEntry.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacBWPoolEntry.setDescription("Each entry in this table holds the total bandwidth that this pool provides and the corresponding allocation to the traffic classes.")


class _CggsnUmtsQosCacBWPoolName_Type(SnmpAdminString):
    """Custom type cggsnUmtsQosCacBWPoolName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 40),
    )


_CggsnUmtsQosCacBWPoolName_Type.__name__ = "SnmpAdminString"
_CggsnUmtsQosCacBWPoolName_Object = MibTableColumn
cggsnUmtsQosCacBWPoolName = _CggsnUmtsQosCacBWPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 5, 1, 1),
    _CggsnUmtsQosCacBWPoolName_Type()
)
cggsnUmtsQosCacBWPoolName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacBWPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacBWPoolName.setDescription("This object is the name of the virtual bandwidth pool which will be attached to the APN.")
_CggsnUmtsQosCacBWPoolRowStatus_Type = RowStatus
_CggsnUmtsQosCacBWPoolRowStatus_Object = MibTableColumn
cggsnUmtsQosCacBWPoolRowStatus = _CggsnUmtsQosCacBWPoolRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 5, 1, 2),
    _CggsnUmtsQosCacBWPoolRowStatus_Type()
)
cggsnUmtsQosCacBWPoolRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacBWPoolRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacBWPoolRowStatus.setDescription("This object is used to create a new row or delete an existing row in this table. To create a row, set this object to 'createAndGo'. To delete a row, set this object to 'destroy'.")


class _CggsnUmtsQosCacBWPoolBWVal_Type(Unsigned32):
    """Custom type cggsnUmtsQosCacBWPoolBWVal based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CggsnUmtsQosCacBWPoolBWVal_Type.__name__ = "Unsigned32"
_CggsnUmtsQosCacBWPoolBWVal_Object = MibTableColumn
cggsnUmtsQosCacBWPoolBWVal = _CggsnUmtsQosCacBWPoolBWVal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 5, 1, 3),
    _CggsnUmtsQosCacBWPoolBWVal_Type()
)
cggsnUmtsQosCacBWPoolBWVal.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacBWPoolBWVal.setStatus("current")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacBWPoolBWVal.setUnits("Kbps")
if mibBuilder.loadTexts:
    cggsnUmtsQosCacBWPoolBWVal.setDescription("This object defines the total bandwidth for this pool. This object is a must while creating a row in this table.")
_CggsnQosBWPoolTrafClassTable_Object = MibTable
cggsnQosBWPoolTrafClassTable = _CggsnQosBWPoolTrafClassTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 6)
)
if mibBuilder.loadTexts:
    cggsnQosBWPoolTrafClassTable.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosBWPoolTrafClassTable.setDescription("This table is the sub table of cggsnUmtsQosCacBWPoolTable. This contains all the traffic class bandwidth allocation in percentage or absolute value. The total value of the bandwidth allocated for different traffic class per pool must not exceed 100 percent or the absolute value (4294967295). The SNMP entity creates a conceptual row when the user configures the bandwidth allocation for the traffic class defined in cggsnQosBWPoolTrafClass and if the corresponding conceptual row is present in cggsnUmtsQosCacBWPoolTable. The SNMP entity deletes the conceptual row(s) when the user unconfigures the bandwidth allocation for the traffic class or the corresponding conceptual row is deleted from cggsnUmtsQosCacBWPoolTable. However, if there are active PDP in the APN using this pool, then the conceptual row cannot be deleted. The SNMP entity modifies the conceptual row when the user changes the bandwidth allocation for a traffic class. However, if there are active PDPs in the APN using this pool, then only value greater than previous allocation is accepted.")
_CggsnQosBWPoolTrafClassEntry_Object = MibTableRow
cggsnQosBWPoolTrafClassEntry = _CggsnQosBWPoolTrafClassEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 6, 1)
)
cggsnQosBWPoolTrafClassEntry.setIndexNames(
    (0, "CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacBWPoolName"),
    (0, "CISCO-GGSN-QOS-MIB", "cggsnQosBWPoolTrafClass"),
)
if mibBuilder.loadTexts:
    cggsnQosBWPoolTrafClassEntry.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosBWPoolTrafClassEntry.setDescription("Each entry in this table holds the allocation of bandwidth for a traffic class in percentage or absolute value.")
_CggsnQosBWPoolTrafClass_Type = UmtsQosTrafficClass
_CggsnQosBWPoolTrafClass_Object = MibTableColumn
cggsnQosBWPoolTrafClass = _CggsnQosBWPoolTrafClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 6, 1, 1),
    _CggsnQosBWPoolTrafClass_Type()
)
cggsnQosBWPoolTrafClass.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cggsnQosBWPoolTrafClass.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosBWPoolTrafClass.setDescription("This object defines the traffic class for which the allocation of bandwidth is needed.")
_CggsnQosBWPoolTrafClassRowStatus_Type = RowStatus
_CggsnQosBWPoolTrafClassRowStatus_Object = MibTableColumn
cggsnQosBWPoolTrafClassRowStatus = _CggsnQosBWPoolTrafClassRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 6, 1, 2),
    _CggsnQosBWPoolTrafClassRowStatus_Type()
)
cggsnQosBWPoolTrafClassRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cggsnQosBWPoolTrafClassRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosBWPoolTrafClassRowStatus.setDescription("This object is used to create a new row or delete an existing row in this table. To create a row, set this object to 'createAndGo'. To delete a row, set this object to 'destroy'.")


class _CggsnQosBWPoolTrafClassPercent_Type(TruthValue):
    """Custom type cggsnQosBWPoolTrafClassPercent based on TruthValue"""
    defaultValue = 2


_CggsnQosBWPoolTrafClassPercent_Type.__name__ = "TruthValue"
_CggsnQosBWPoolTrafClassPercent_Object = MibTableColumn
cggsnQosBWPoolTrafClassPercent = _CggsnQosBWPoolTrafClassPercent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 6, 1, 3),
    _CggsnQosBWPoolTrafClassPercent_Type()
)
cggsnQosBWPoolTrafClassPercent.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cggsnQosBWPoolTrafClassPercent.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosBWPoolTrafClassPercent.setDescription("This object is to specify whether the bandwidth allocation should be considered as percentage or absolute value. If this object is set to 'true', then the bandwidth reserved will be in percentage, given by cggsnQosBWPoolTrafClassPerVal. If this object is set to 'false', then the bandwidth reserved will be in absolute value given by cggsnQosBWPoolTrafClassAbsVal. All the entries can either have the unit as percent or absolute but not both.")


class _CggsnQosBWPoolTrafClassPerVal_Type(Integer32):
    """Custom type cggsnQosBWPoolTrafClassPerVal based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CggsnQosBWPoolTrafClassPerVal_Type.__name__ = "Integer32"
_CggsnQosBWPoolTrafClassPerVal_Object = MibTableColumn
cggsnQosBWPoolTrafClassPerVal = _CggsnQosBWPoolTrafClassPerVal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 6, 1, 4),
    _CggsnQosBWPoolTrafClassPerVal_Type()
)
cggsnQosBWPoolTrafClassPerVal.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cggsnQosBWPoolTrafClassPerVal.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosBWPoolTrafClassPerVal.setDescription("This object denotes the percent of bandwidth allocated for the traffic class set in cggsnQosBWPoolTrafClass. This object will be valid and can be set only if cggsnQosBWPoolTrafClassPercent is set to 'true'.")


class _CggsnQosBWPoolTrafClassAbsVal_Type(Unsigned32):
    """Custom type cggsnQosBWPoolTrafClassAbsVal based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CggsnQosBWPoolTrafClassAbsVal_Type.__name__ = "Unsigned32"
_CggsnQosBWPoolTrafClassAbsVal_Object = MibTableColumn
cggsnQosBWPoolTrafClassAbsVal = _CggsnQosBWPoolTrafClassAbsVal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 6, 1, 5),
    _CggsnQosBWPoolTrafClassAbsVal_Type()
)
cggsnQosBWPoolTrafClassAbsVal.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cggsnQosBWPoolTrafClassAbsVal.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosBWPoolTrafClassAbsVal.setDescription("This object denotes the absolute value of bandwidth allocated for the traffic class set in cggsnQosBWPoolTrafClass. This object will be valid and can be set only if cggsnQosBWPoolTrafClassPercent is set to 'false'.")


class _CggsnQosBWPoolTrafClassAvailBw_Type(Unsigned32):
    """Custom type cggsnQosBWPoolTrafClassAvailBw based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CggsnQosBWPoolTrafClassAvailBw_Type.__name__ = "Unsigned32"
_CggsnQosBWPoolTrafClassAvailBw_Object = MibTableColumn
cggsnQosBWPoolTrafClassAvailBw = _CggsnQosBWPoolTrafClassAvailBw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 1, 3, 4, 6, 1, 6),
    _CggsnQosBWPoolTrafClassAvailBw_Type()
)
cggsnQosBWPoolTrafClassAvailBw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cggsnQosBWPoolTrafClassAvailBw.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosBWPoolTrafClassAvailBw.setDescription("This object denotes the absolute available bandwidth left unused for traffic class set in cggsnQosBWPoolTrafClass.")
_CggsnQosMIBConformances_ObjectIdentity = ObjectIdentity
cggsnQosMIBConformances = _CggsnQosMIBConformances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 2)
)
_CggsnQosMIBCompliances_ObjectIdentity = ObjectIdentity
cggsnQosMIBCompliances = _CggsnQosMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 2, 1)
)
_CggsnQosMIBGroups_ObjectIdentity = ObjectIdentity
cggsnQosMIBGroups = _CggsnQosMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 2, 2)
)

# Managed Objects groups

cggsnQosGeneralConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 2, 2, 1)
)
cggsnQosGeneralConfigGroup.setObjects(
      *(("CISCO-GGSN-QOS-MIB", "cggsnQosMappingMethod"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosMappedIpTos"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosCurrentPdps"))
)
if mibBuilder.loadTexts:
    cggsnQosGeneralConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosGeneralConfigGroup.setDescription("A collection of objects providing general QoS configurations.")

cggsnQosCanonicalQosGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 2, 2, 2)
)
cggsnQosCanonicalQosGroup.setObjects(
      *(("CISCO-GGSN-QOS-MIB", "cggsnQosTotalBandwidthResrc"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosCurrentUsedBandwidth"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosPremiumMtDeviationFactor"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosBestEffrtBandWidthFactor"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosPremiumMeanThroughput"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosNormalMeanThroughput"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosBestEffortMeanThroughput"))
)
if mibBuilder.loadTexts:
    cggsnQosCanonicalQosGroup.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosCanonicalQosGroup.setDescription("A collection of objects specific to Canonical QoS on GGSN.")

cggsnQosUmtsQosGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 2, 2, 3)
)
cggsnQosUmtsQosGroup.setObjects(
      *(("CISCO-GGSN-QOS-MIB", "cggsnQosUmtsDiffServPhbgroup"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosUmtsPdps"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosDscp"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosUmtsDscpUnmodified"))
)
if mibBuilder.loadTexts:
    cggsnQosUmtsQosGroup.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosUmtsQosGroup.setDescription("A collection of objects pertaining to the UMTS QoS on GGSN. ")

cggsnQosUmtsCacGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 2, 2, 4)
)
cggsnQosUmtsCacGroup.setObjects(
      *(("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosMapImsSigTrafClass"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosMapImsSigTrafHandPri"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacRowStatus"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacMaxPdp"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacPdpThreshold"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacMaxTrafficClass"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacMaxTrafHandPrio"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacMaxThruPut"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacMaxThruPutReject"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacMaxDelayClass"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacMaxDelayClassRej"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacTcRowStatus"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacTcBitRate"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacTcReject"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacBWPoolRowStatus"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacBWPoolBWVal"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosBWPoolTrafClassRowStatus"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosBWPoolTrafClassPercent"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosBWPoolTrafClassPerVal"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosBWPoolTrafClassAbsVal"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosBWPoolTrafClassAvailBw"))
)
if mibBuilder.loadTexts:
    cggsnQosUmtsCacGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cggsnQosUmtsCacGroup.setDescription("A collection of objects pertaining to the CAC on GGSN. This group is deprecated by cggsnQosUmtsCacGroupRev1.")

cggsnQosUmtsCacGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 2, 2, 5)
)
cggsnQosUmtsCacGroupRev1.setObjects(
      *(("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacRowStatus"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacMaxPdp"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacPdpThreshold"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacMaxTrafficClass"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacMaxTrafHandPrio"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacMaxThruPut"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacMaxThruPutReject"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacMaxDelayClass"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacMaxDelayClassRej"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacTcRowStatus"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacTcBitRate"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacTcReject"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacBWPoolRowStatus"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacBWPoolBWVal"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosBWPoolTrafClassRowStatus"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosBWPoolTrafClassPercent"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosBWPoolTrafClassPerVal"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosBWPoolTrafClassAbsVal"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosBWPoolTrafClassAvailBw"))
)
if mibBuilder.loadTexts:
    cggsnQosUmtsCacGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cggsnQosUmtsCacGroupRev1.setDescription("A collection of objects pertaining to the CAC on GGSN. This is deprecated by cggsnQosUmtsCacGroupRev2.")

cggsnQosUmtsCacGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 2, 2, 6)
)
cggsnQosUmtsCacGroupRev2.setObjects(
      *(("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacRowStatus"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacMaxPdp"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacPdpThreshold"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacMaxTrafficClass"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacMaxTrafHandPrio"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacMaxThruPut"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacMaxThruPutReject"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacMaxDelayClass"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacMaxDelayClassRej"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacTcRowStatus"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacTcReject"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacTcRevBitRate"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacBWPoolRowStatus"),
        ("CISCO-GGSN-QOS-MIB", "cggsnUmtsQosCacBWPoolBWVal"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosBWPoolTrafClassRowStatus"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosBWPoolTrafClassPercent"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosBWPoolTrafClassPerVal"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosBWPoolTrafClassAbsVal"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosBWPoolTrafClassAvailBw"))
)
if mibBuilder.loadTexts:
    cggsnQosUmtsCacGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cggsnQosUmtsCacGroupRev2.setDescription("A collection of objects pertaining to the CAC on GGSN.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cggsnQosMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 2, 1, 1)
)
cggsnQosMIBCompliance.setObjects(
      *(("CISCO-GGSN-QOS-MIB", "cggsnQosGeneralConfigGroup"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosCanonicalQosGroup"))
)
if mibBuilder.loadTexts:
    cggsnQosMIBCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    cggsnQosMIBCompliance.setDescription("The compliance statements for entities which implement the CISCO-GGSN-QOS-MIB. This compliance has been deprecated by cggsnQosMIBComplianceRev1.")

cggsnQosMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 2, 1, 2)
)
cggsnQosMIBComplianceRev1.setObjects(
      *(("CISCO-GGSN-QOS-MIB", "cggsnQosGeneralConfigGroup"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosCanonicalQosGroup"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosUmtsQosGroup"))
)
if mibBuilder.loadTexts:
    cggsnQosMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cggsnQosMIBComplianceRev1.setDescription("The compliance statements for entities which implement the CISCO-GGSN-QOS-MIB.")

cggsnQosMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 2, 1, 3)
)
cggsnQosMIBComplianceRev2.setObjects(
      *(("CISCO-GGSN-QOS-MIB", "cggsnQosGeneralConfigGroup"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosCanonicalQosGroup"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosUmtsQosGroup"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosUmtsCacGroup"))
)
if mibBuilder.loadTexts:
    cggsnQosMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cggsnQosMIBComplianceRev2.setDescription("The compliance statements for entities which implement the CISCO-GGSN-QOS-MIB.")

cggsnQosMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 2, 1, 4)
)
cggsnQosMIBComplianceRev3.setObjects(
      *(("CISCO-GGSN-QOS-MIB", "cggsnQosGeneralConfigGroup"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosCanonicalQosGroup"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosUmtsQosGroup"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosUmtsCacGroupRev1"))
)
if mibBuilder.loadTexts:
    cggsnQosMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cggsnQosMIBComplianceRev3.setDescription("The compliance statements for entities which implement the CISCO-GGSN-QOS-MIB. This is deprecated by cggsnQosMIBComplianceRev4.")

cggsnQosMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 241, 2, 1, 5)
)
cggsnQosMIBComplianceRev4.setObjects(
      *(("CISCO-GGSN-QOS-MIB", "cggsnQosGeneralConfigGroup"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosCanonicalQosGroup"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosUmtsQosGroup"),
        ("CISCO-GGSN-QOS-MIB", "cggsnQosUmtsCacGroupRev2"))
)
if mibBuilder.loadTexts:
    cggsnQosMIBComplianceRev4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cggsnQosMIBComplianceRev4.setDescription("The compliance statements for entities which implement the CISCO-GGSN-QOS-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-GGSN-QOS-MIB",
    **{"UmtsQosTrafficClass": UmtsQosTrafficClass,
       "cggsnQosMIB": cggsnQosMIB,
       "cggsnQosMIBObjects": cggsnQosMIBObjects,
       "cggsnQosGeneralConfig": cggsnQosGeneralConfig,
       "cggsnQosMappingMethod": cggsnQosMappingMethod,
       "cggsnQosClassIpTosMapTable": cggsnQosClassIpTosMapTable,
       "cggsnQosClassIpTosMapEntry": cggsnQosClassIpTosMapEntry,
       "cggsnQosClass": cggsnQosClass,
       "cggsnQosMappedIpTos": cggsnQosMappedIpTos,
       "cggsnQosCurrentPdps": cggsnQosCurrentPdps,
       "cggsnQosCanonicalQos": cggsnQosCanonicalQos,
       "cggsnQosTotalBandwidthResrc": cggsnQosTotalBandwidthResrc,
       "cggsnQosCurrentUsedBandwidth": cggsnQosCurrentUsedBandwidth,
       "cggsnQosPremiumMtDeviationFactor": cggsnQosPremiumMtDeviationFactor,
       "cggsnQosBestEffrtBandWidthFactor": cggsnQosBestEffrtBandWidthFactor,
       "cggsnQosPremiumMeanThroughput": cggsnQosPremiumMeanThroughput,
       "cggsnQosNormalMeanThroughput": cggsnQosNormalMeanThroughput,
       "cggsnQosBestEffortMeanThroughput": cggsnQosBestEffortMeanThroughput,
       "cggsnQosUmtsQos": cggsnQosUmtsQos,
       "cggsnQosTrafficClassPhbTable": cggsnQosTrafficClassPhbTable,
       "cggsnQosTrafficClassPhbEntry": cggsnQosTrafficClassPhbEntry,
       "cggsnQosUmtsTrafficClass": cggsnQosUmtsTrafficClass,
       "cggsnQosUmtsDiffServPhbgroup": cggsnQosUmtsDiffServPhbgroup,
       "cggsnQosUmtsPdps": cggsnQosUmtsPdps,
       "cggsnQosPhbToDscpMapTable": cggsnQosPhbToDscpMapTable,
       "cggsnQosPhbToDscpMapEntry": cggsnQosPhbToDscpMapEntry,
       "cggsnQosDiffServPhb": cggsnQosDiffServPhb,
       "cggsnQosDscp": cggsnQosDscp,
       "cggsnQosUmtsDscpUnmodified": cggsnQosUmtsDscpUnmodified,
       "cggsnQosUmtsCac": cggsnQosUmtsCac,
       "cggsnUmtsQosMapImsSigTrafClass": cggsnUmtsQosMapImsSigTrafClass,
       "cggsnUmtsQosMapImsSigTrafHandPri": cggsnUmtsQosMapImsSigTrafHandPri,
       "cggsnUmtsQosCacPolicyTable": cggsnUmtsQosCacPolicyTable,
       "cggsnUmtsQosCacPolicyEntry": cggsnUmtsQosCacPolicyEntry,
       "cggsnUmtsQosCacPolicyName": cggsnUmtsQosCacPolicyName,
       "cggsnUmtsQosCacRowStatus": cggsnUmtsQosCacRowStatus,
       "cggsnUmtsQosCacMaxPdp": cggsnUmtsQosCacMaxPdp,
       "cggsnUmtsQosCacPdpThreshold": cggsnUmtsQosCacPdpThreshold,
       "cggsnUmtsQosCacMaxTrafficClass": cggsnUmtsQosCacMaxTrafficClass,
       "cggsnUmtsQosCacMaxTrafHandPrio": cggsnUmtsQosCacMaxTrafHandPrio,
       "cggsnUmtsQosCacMaxThruPut": cggsnUmtsQosCacMaxThruPut,
       "cggsnUmtsQosCacMaxThruPutReject": cggsnUmtsQosCacMaxThruPutReject,
       "cggsnUmtsQosCacMaxDelayClass": cggsnUmtsQosCacMaxDelayClass,
       "cggsnUmtsQosCacMaxDelayClassRej": cggsnUmtsQosCacMaxDelayClassRej,
       "cggsnUmtsQosCacTcTable": cggsnUmtsQosCacTcTable,
       "cggsnUmtsQosCacTcEntry": cggsnUmtsQosCacTcEntry,
       "cggsnUmtsQosCacTcTrafClass": cggsnUmtsQosCacTcTrafClass,
       "cggsnUmtsQosCacTcBitRateType": cggsnUmtsQosCacTcBitRateType,
       "cggsnUmtsQosCacTcDirection": cggsnUmtsQosCacTcDirection,
       "cggsnUmtsQosCacTcRowStatus": cggsnUmtsQosCacTcRowStatus,
       "cggsnUmtsQosCacTcBitRate": cggsnUmtsQosCacTcBitRate,
       "cggsnUmtsQosCacTcReject": cggsnUmtsQosCacTcReject,
       "cggsnUmtsQosCacTcRevBitRate": cggsnUmtsQosCacTcRevBitRate,
       "cggsnUmtsQosCacBWPoolTable": cggsnUmtsQosCacBWPoolTable,
       "cggsnUmtsQosCacBWPoolEntry": cggsnUmtsQosCacBWPoolEntry,
       "cggsnUmtsQosCacBWPoolName": cggsnUmtsQosCacBWPoolName,
       "cggsnUmtsQosCacBWPoolRowStatus": cggsnUmtsQosCacBWPoolRowStatus,
       "cggsnUmtsQosCacBWPoolBWVal": cggsnUmtsQosCacBWPoolBWVal,
       "cggsnQosBWPoolTrafClassTable": cggsnQosBWPoolTrafClassTable,
       "cggsnQosBWPoolTrafClassEntry": cggsnQosBWPoolTrafClassEntry,
       "cggsnQosBWPoolTrafClass": cggsnQosBWPoolTrafClass,
       "cggsnQosBWPoolTrafClassRowStatus": cggsnQosBWPoolTrafClassRowStatus,
       "cggsnQosBWPoolTrafClassPercent": cggsnQosBWPoolTrafClassPercent,
       "cggsnQosBWPoolTrafClassPerVal": cggsnQosBWPoolTrafClassPerVal,
       "cggsnQosBWPoolTrafClassAbsVal": cggsnQosBWPoolTrafClassAbsVal,
       "cggsnQosBWPoolTrafClassAvailBw": cggsnQosBWPoolTrafClassAvailBw,
       "cggsnQosMIBConformances": cggsnQosMIBConformances,
       "cggsnQosMIBCompliances": cggsnQosMIBCompliances,
       "cggsnQosMIBCompliance": cggsnQosMIBCompliance,
       "cggsnQosMIBComplianceRev1": cggsnQosMIBComplianceRev1,
       "cggsnQosMIBComplianceRev2": cggsnQosMIBComplianceRev2,
       "cggsnQosMIBComplianceRev3": cggsnQosMIBComplianceRev3,
       "cggsnQosMIBComplianceRev4": cggsnQosMIBComplianceRev4,
       "cggsnQosMIBGroups": cggsnQosMIBGroups,
       "cggsnQosGeneralConfigGroup": cggsnQosGeneralConfigGroup,
       "cggsnQosCanonicalQosGroup": cggsnQosCanonicalQosGroup,
       "cggsnQosUmtsQosGroup": cggsnQosUmtsQosGroup,
       "cggsnQosUmtsCacGroup": cggsnQosUmtsCacGroup,
       "cggsnQosUmtsCacGroupRev1": cggsnQosUmtsCacGroupRev1,
       "cggsnQosUmtsCacGroupRev2": cggsnQosUmtsCacGroupRev2}
)
