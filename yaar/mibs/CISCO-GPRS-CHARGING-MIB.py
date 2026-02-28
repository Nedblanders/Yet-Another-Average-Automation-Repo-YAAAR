# SNMP MIB module (CISCO-GPRS-CHARGING-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-GPRS-CHARGING-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:29:58 2026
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

(CiscoAlarmSeverity,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoAlarmSeverity")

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
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TestAndIncr,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TestAndIncr",
    "TruthValue")


# MODULE-IDENTITY

ciscoGprsChargingMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 192)
)
if mibBuilder.loadTexts:
    ciscoGprsChargingMIB.setRevisions(
        ("2011-03-04 00:00",
         "2010-07-27 00:00",
         "2010-06-08 00:00",
         "2010-02-01 00:00",
         "2008-12-12 00:00",
         "2008-01-29 00:00",
         "2006-08-18 00:00",
         "2006-04-04 19:00",
         "2005-09-16 18:00",
         "2004-07-26 02:00",
         "2004-03-22 03:00",
         "2002-11-11 17:00",
         "2002-06-05 10:00",
         "2001-12-04 12:00",
         "2001-09-18 16:00",
         "2000-09-21 00:00")
    )
if mibBuilder.loadTexts:
    ciscoGprsChargingMIB.setLastUpdated("201103040000Z")
if mibBuilder.loadTexts:
    ciscoGprsChargingMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoGprsChargingMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-gprs@cisco.com")
if mibBuilder.loadTexts:
    ciscoGprsChargingMIB.setDescription("This MIB module manages the charging related function on the GGSN node of a GPRS system. The following diagram illustrates a simplified GPRS logical architecture with the interface name denotations: +==+ +===+ +====+ +====+ +===+ |MS|-----|BSS|-----|SGSN|---Gn---|GGSN|---Gi---|PDN| +==+ +===+ +====+ +====+ +===+ \\ / Ga Ga \\ +==+ / |CG| +==+ Charging information in GPRS is collected for each MS by SGSNs and GGSNs that are serving that MS. The GGSN collects charging information for each MS based on both external data network usage and the GPRS network resources. Acronyms and terms: APN Access Point Name BSS Base Station System CCA Credit Control Answer CDR Call Detail Record CID Charging Identification CG Charging Gateway CGF Charging Gateway Functionality CGG Charging Gateway Group. DCCA Diameter Credit Control Application ETSI European Telecommunications Standards Institute Ga Name of the interface between SGSN/GGSN and CG Gi Name of the interface between GGSN and PDN Gn Name of the interface between GGSN and SGSN G-CDR Gateway GPRS Support Node-Call Detail Record GGSN Gateway GPRS Support Node GPRS General Packet Radio Service GSM Global System for Mobile communication GTP GPRS Tunneling Protocol GTP' GTP enchanced for charging IE Information Element MS Mobile Station PDN Packet Data Network PDP Packet Data Protocol SGSN Serving GPRS support Node TOS Type of Service. PSD Persistance Storage Device. PTC Packet Transfer Command. EPC Evolved Packet Core PGW PDN Gateway SGW Serving Gateway SPGW When a single physical EPC Gateway acts as both SGW and PGW for a session, then that session is said to be in SPGW mode.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CgprsCgAlarmType(TextualConvention, Integer32):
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
        *(("cgprsCgAlarmCgDown", 1),
          ("cgprsCgAlarmCgUp", 2),
          ("cgprsCgAlarmTransFailure", 3),
          ("cgprsCgAlarmTransSuccess", 4),
          ("cgprsCgAlarmCapacityFull", 5),
          ("cgprsCgAlarmCapacityFree", 6),
          ("cgprsCgAlarmEchoFailure", 7),
          ("cgprsCgAlarmEchoRestored", 8),
          ("cgprsCgAlarmCdrDiscard", 9),
          ("cgprsCgAlarmCdrBuffered", 10),
          ("cgprsCgAlarmChargingDisabled", 11),
          ("cgprsCgAlarmChargingEnabled", 12))
    )

    if mibBuilder.loadTexts:
        description = "Identifies the possible types of GPRS charging gateway and charging related alarm. cgprsCgAlarmCgDown - CG is down. cgprsCgAlarmCgUp - CG is up. cgprsCgAlarmTransFailure - The GGSN has repeatedly failed to receive responses for Data Record Transfer Request Messages from CG. cgprsCgAlarmTransSuccess - The GGSN has successfully sent Data Record Transfer Request Message to CG after the failure. cgprsCgAlarmCapacityFull - The GGSN is out of memory and has failed to buffer a G-CDR internally. cgprsCgAlarmCapacityFree - The GGSN is able to buffer G-CDR after the failure to buffer G-CDRs. cgprsCgAlarmEchoFailure - The GGSN has repeatedly failed to receive the Echo Response Messages from the CG for the Echo Request message. cgprsCgAlarmEchoRestored - The GGSN has got the Echo Response from the CG after the cgprsCgAlarmEchoFailure has been detected. cgprsCgAlarmCdrDiscard - The G-CDRs are discarded. cgprsCgAlarmCdrDiscardRestored - This is to indicate that GGSN has started buffering G-CDRs after cgprsCgAlarmCdrDiscard has occured. cgprsCgAlarmChargingDisabled - Indicates that charging transactions on the GGSN are disabled. cgprsCgAlarmChargingEnabled - Indicates that charging transactions on the GGSN are enabled."


class CgprsCgGatewayType(TextualConvention, Integer32):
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
        *(("cgprsCgGatewayPrimary", 1),
          ("cgprsCgGatewaySecondary", 2),
          ("cgprsCgGatewayTertiary", 3))
    )

    if mibBuilder.loadTexts:
        description = "Identifies the possible types of GPRS charging gateway. cgprsCgGatewayPrimary - Indicates it is a primary charging gateway. cgprsCgGatewaySecondary - Indicates it is a secondary charging gateway. cgprsCgGatewayTertiary - Indicates it is a tertiary charging gateway."


# MIB Managed Objects in the order of their OIDs

_CiscoGprsChargingMIBObjects_ObjectIdentity = ObjectIdentity
ciscoGprsChargingMIBObjects = _CiscoGprsChargingMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1)
)
_CiscoGprsChargingConfig_ObjectIdentity = ObjectIdentity
ciscoGprsChargingConfig = _CiscoGprsChargingConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1)
)


class _CgprsCgEnable_Type(TruthValue):
    """Custom type cgprsCgEnable based on TruthValue"""
    defaultValue = 1


_CgprsCgEnable_Type.__name__ = "TruthValue"
_CgprsCgEnable_Object = MibScalar
cgprsCgEnable = _CgprsCgEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 1),
    _CgprsCgEnable_Type()
)
cgprsCgEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgEnable.setDescription("This object is used to enable/disable the charging transaction feature on the GGSN. When the object is set to 'true', charging processing is enabled on the GGSN.")


class _CgprsCgCdrLocalSeqNumEnable_Type(TruthValue):
    """Custom type cgprsCgCdrLocalSeqNumEnable based on TruthValue"""
    defaultValue = 2


_CgprsCgCdrLocalSeqNumEnable_Type.__name__ = "TruthValue"
_CgprsCgCdrLocalSeqNumEnable_Object = MibScalar
cgprsCgCdrLocalSeqNumEnable = _CgprsCgCdrLocalSeqNumEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 2),
    _CgprsCgCdrLocalSeqNumEnable_Type()
)
cgprsCgCdrLocalSeqNumEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgCdrLocalSeqNumEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCdrLocalSeqNumEnable.setDescription("This object is used to enable/disable the feature of using the local record sequence number field in G-CDRs on the GGSN. When the object is set to 'true', the G-CDRs contain the local record sequence number in the CDR.")


class _CgprsCgCdrNodeIdEnable_Type(TruthValue):
    """Custom type cgprsCgCdrNodeIdEnable based on TruthValue"""
    defaultValue = 2


_CgprsCgCdrNodeIdEnable_Type.__name__ = "TruthValue"
_CgprsCgCdrNodeIdEnable_Object = MibScalar
cgprsCgCdrNodeIdEnable = _CgprsCgCdrNodeIdEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 3),
    _CgprsCgCdrNodeIdEnable_Type()
)
cgprsCgCdrNodeIdEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgCdrNodeIdEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCdrNodeIdEnable.setDescription("This object is used to enable/disable the feature of using the NodeID field in G-CDRs on the GGSN. When the object is set to 'true', the G-CDRs include the NodeID field.")


class _CgprsCgFlowControlEcho_Type(TruthValue):
    """Custom type cgprsCgFlowControlEcho based on TruthValue"""
    defaultValue = 2


_CgprsCgFlowControlEcho_Type.__name__ = "TruthValue"
_CgprsCgFlowControlEcho_Object = MibScalar
cgprsCgFlowControlEcho = _CgprsCgFlowControlEcho_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 4),
    _CgprsCgFlowControlEcho_Type()
)
cgprsCgFlowControlEcho.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgFlowControlEcho.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgFlowControlEcho.setDescription("This object is used to enable/disable flow control between the GGSN and CG. When the object is set to 'true', the GGSN enables private extension information element in the echo request. This is used for maintaining flow control on packets transmitted to the CG.")


class _CgprsCgCdrPktsStatEnable_Type(TruthValue):
    """Custom type cgprsCgCdrPktsStatEnable based on TruthValue"""
    defaultValue = 2


_CgprsCgCdrPktsStatEnable_Type.__name__ = "TruthValue"
_CgprsCgCdrPktsStatEnable_Object = MibScalar
cgprsCgCdrPktsStatEnable = _CgprsCgCdrPktsStatEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 5),
    _CgprsCgCdrPktsStatEnable_Type()
)
cgprsCgCdrPktsStatEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgCdrPktsStatEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCdrPktsStatEnable.setDescription("This object is used to enable/disable G-CDR packet statistics collection. When the object is set to 'true', the G-CDR is enabled to collect the packet statistics from cgprsGtpChargingPktsUplink and cgprsGtpChargingPktsDownlink object.")


class _CgprsCgCdrNonPrimaryEnable_Type(TruthValue):
    """Custom type cgprsCgCdrNonPrimaryEnable based on TruthValue"""
    defaultValue = 1


_CgprsCgCdrNonPrimaryEnable_Type.__name__ = "TruthValue"
_CgprsCgCdrNonPrimaryEnable_Object = MibScalar
cgprsCgCdrNonPrimaryEnable = _CgprsCgCdrNonPrimaryEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 6),
    _CgprsCgCdrNonPrimaryEnable_Type()
)
cgprsCgCdrNonPrimaryEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgCdrNonPrimaryEnable.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsCgCdrNonPrimaryEnable.setDescription("This object controls the generation of non-primary partial CDRs on GGSN as follows: 'true(1)' - the generation of non-primary partial CDRs is enabled. 'false(2)'- the generation of non-primary partial CDRs is disabled and all partial CDRs have the same content of primary partial CDRs.")


class _CgprsCgCdrAggreLimit_Type(Unsigned32):
    """Custom type cgprsCgCdrAggreLimit based on Unsigned32"""
    defaultValue = 255

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CgprsCgCdrAggreLimit_Type.__name__ = "Unsigned32"
_CgprsCgCdrAggreLimit_Object = MibScalar
cgprsCgCdrAggreLimit = _CgprsCgCdrAggreLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 7),
    _CgprsCgCdrAggreLimit_Type()
)
cgprsCgCdrAggreLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgCdrAggreLimit.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCdrAggreLimit.setUnits("CDRs")
if mibBuilder.loadTexts:
    cgprsCgCdrAggreLimit.setDescription("The Maximum number of G-CDRs that can be aggregated in a charging data transfer message to a CG.")


class _CgprsCgTransInterval_Type(Unsigned32):
    """Custom type cgprsCgTransInterval based on Unsigned32"""
    defaultValue = 105

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CgprsCgTransInterval_Type.__name__ = "Unsigned32"
_CgprsCgTransInterval_Object = MibScalar
cgprsCgTransInterval = _CgprsCgTransInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 8),
    _CgprsCgTransInterval_Type()
)
cgprsCgTransInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgTransInterval.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgTransInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cgprsCgTransInterval.setDescription("Specifies the time interval between transfers of GPRS charging data for a PDP context (user session) between the GGSN and the charging gateway.")


class _CgprsCgPktsQSize_Type(Unsigned32):
    """Custom type cgprsCgPktsQSize based on Unsigned32"""
    defaultValue = 128

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 512),
    )


_CgprsCgPktsQSize_Type.__name__ = "Unsigned32"
_CgprsCgPktsQSize_Object = MibScalar
cgprsCgPktsQSize = _CgprsCgPktsQSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 9),
    _CgprsCgPktsQSize_Type()
)
cgprsCgPktsQSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgPktsQSize.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgPktsQSize.setUnits("PDUs")
if mibBuilder.loadTexts:
    cgprsCgPktsQSize.setDescription("The maximum size of the GGSN's queue of outstanding charging data transfer requests.")


class _CgprsCgPathRequest_Type(Unsigned32):
    """Custom type cgprsCgPathRequest based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10),
    )


_CgprsCgPathRequest_Type.__name__ = "Unsigned32"
_CgprsCgPathRequest_Object = MibScalar
cgprsCgPathRequest = _CgprsCgPathRequest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 10),
    _CgprsCgPathRequest_Type()
)
cgprsCgPathRequest.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgPathRequest.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgPathRequest.setUnits("minutes")
if mibBuilder.loadTexts:
    cgprsCgPathRequest.setDescription("The time interval between two TCP connection establishment retry attempts if the TCP connection can't be established for the communication with CG.")


class _CgprsCgContainerVolThresh_Type(Unsigned32):
    """Custom type cgprsCgContainerVolThresh based on Unsigned32"""
    defaultValue = 1048576

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CgprsCgContainerVolThresh_Type.__name__ = "Unsigned32"
_CgprsCgContainerVolThresh_Object = MibScalar
cgprsCgContainerVolThresh = _CgprsCgContainerVolThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 11),
    _CgprsCgContainerVolThresh_Type()
)
cgprsCgContainerVolThresh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgContainerVolThresh.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgContainerVolThresh.setUnits("bytes")
if mibBuilder.loadTexts:
    cgprsCgContainerVolThresh.setDescription("The traffic volume threshold that triggers addition of a container and closing the G-CDR.")


class _CgprsCgMapDataTos_Type(Unsigned32):
    """Custom type cgprsCgMapDataTos based on Unsigned32"""
    defaultValue = 3

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 5),
    )


_CgprsCgMapDataTos_Type.__name__ = "Unsigned32"
_CgprsCgMapDataTos_Object = MibScalar
cgprsCgMapDataTos = _CgprsCgMapDataTos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 12),
    _CgprsCgMapDataTos_Type()
)
cgprsCgMapDataTos.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgMapDataTos.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgMapDataTos.setDescription("Specifies a IP Type of Service (TOS) mapping for GPRS charging data packets transmitted by the GGSN. A higher TOS mapping value indicates a higher service priority. The values '6' and '7' are not used in the mapping.")


class _CgprsCgPathProtocol_Type(Integer32):
    """Custom type cgprsCgPathProtocol based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("udp", 1),
          ("tcp", 2))
    )


_CgprsCgPathProtocol_Type.__name__ = "Integer32"
_CgprsCgPathProtocol_Object = MibScalar
cgprsCgPathProtocol = _CgprsCgPathProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 13),
    _CgprsCgPathProtocol_Type()
)
cgprsCgPathProtocol.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgPathProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgPathProtocol.setDescription("Specifies the transport protocol used by the GGSN to transmit and receive charging data to and from a CG. udp - use UDP for charging data transfers. tcp - use TCP for charging data transfers.")


class _CgprsCgServerSwitchTimeout_Type(Unsigned32):
    """Custom type cgprsCgServerSwitchTimeout based on Unsigned32"""
    defaultValue = 60

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 300),
    )


_CgprsCgServerSwitchTimeout_Type.__name__ = "Unsigned32"
_CgprsCgServerSwitchTimeout_Object = MibScalar
cgprsCgServerSwitchTimeout = _CgprsCgServerSwitchTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 14),
    _CgprsCgServerSwitchTimeout_Type()
)
cgprsCgServerSwitchTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgServerSwitchTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgServerSwitchTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cgprsCgServerSwitchTimeout.setDescription("A timeout value that determines when the GGSN attempts to switch over to an alternate CG after a destination CG cannot be located or becomes unusable. Setting value 0 disables this feature.")


class _CgprsCgConditionLimit_Type(Unsigned32):
    """Custom type cgprsCgConditionLimit based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CgprsCgConditionLimit_Type.__name__ = "Unsigned32"
_CgprsCgConditionLimit_Object = MibScalar
cgprsCgConditionLimit = _CgprsCgConditionLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 15),
    _CgprsCgConditionLimit_Type()
)
cgprsCgConditionLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgConditionLimit.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgConditionLimit.setDescription("The maximum number of charging condition changes to trigger closure of a G-CDR partial record. When the maximum number is reached, the G-CDR is closed and a new partial G-CDR is opened.")


class _CgprsCgGtpPrimePort_Type(Unsigned32):
    """Custom type cgprsCgGtpPrimePort based on Unsigned32"""
    defaultValue = 3386

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1024, 10000),
    )


_CgprsCgGtpPrimePort_Type.__name__ = "Unsigned32"
_CgprsCgGtpPrimePort_Object = MibScalar
cgprsCgGtpPrimePort = _CgprsCgGtpPrimePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 16),
    _CgprsCgGtpPrimePort_Type()
)
cgprsCgGtpPrimePort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgGtpPrimePort.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGtpPrimePort.setDescription("The destination port for transferring G-CDR between GGSN and CG. The port number is used for both UDP and TCP.")


class _CgprsCgN3BufferSize_Type(Unsigned32):
    """Custom type cgprsCgN3BufferSize based on Unsigned32"""
    defaultValue = 1460

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(300, 1460),
    )


_CgprsCgN3BufferSize_Type.__name__ = "Unsigned32"
_CgprsCgN3BufferSize_Object = MibScalar
cgprsCgN3BufferSize = _CgprsCgN3BufferSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 17),
    _CgprsCgN3BufferSize_Type()
)
cgprsCgN3BufferSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgN3BufferSize.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgN3BufferSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cgprsCgN3BufferSize.setDescription("The transmit buffer size for sending GTP' PDU.")


class _CgprsCgChargeForRoamersOnly_Type(TruthValue):
    """Custom type cgprsCgChargeForRoamersOnly based on TruthValue"""
    defaultValue = 2


_CgprsCgChargeForRoamersOnly_Type.__name__ = "TruthValue"
_CgprsCgChargeForRoamersOnly_Object = MibScalar
cgprsCgChargeForRoamersOnly = _CgprsCgChargeForRoamersOnly_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 18),
    _CgprsCgChargeForRoamersOnly_Type()
)
cgprsCgChargeForRoamersOnly.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgChargeForRoamersOnly.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgChargeForRoamersOnly.setDescription("This object is used to indicate to the GGSN that it needs to generate CDRs only for roamers. When the object is set to 'false' GGSN will generate CDRs for non-roamers also. This option only affects new PDP contexts while the ones that have already been created are not affected.")


class _CgprsCgTariffTimeMaxEntries_Type(Unsigned32):
    """Custom type cgprsCgTariffTimeMaxEntries based on Unsigned32"""
    defaultValue = 32

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CgprsCgTariffTimeMaxEntries_Type.__name__ = "Unsigned32"
_CgprsCgTariffTimeMaxEntries_Object = MibScalar
cgprsCgTariffTimeMaxEntries = _CgprsCgTariffTimeMaxEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 19),
    _CgprsCgTariffTimeMaxEntries_Type()
)
cgprsCgTariffTimeMaxEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgTariffTimeMaxEntries.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgTariffTimeMaxEntries.setDescription("Indicates the upper limit on the number of entries that the cgprsCgTariffTimeTable may contain.")
_CgprsCgTariffTimeNextIndex_Type = TestAndIncr
_CgprsCgTariffTimeNextIndex_Object = MibScalar
cgprsCgTariffTimeNextIndex = _CgprsCgTariffTimeNextIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 20),
    _CgprsCgTariffTimeNextIndex_Type()
)
cgprsCgTariffTimeNextIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgTariffTimeNextIndex.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgTariffTimeNextIndex.setDescription("This object contains an appropriate value to be used for cgprsCgTariffTimeIndex when creating entries in the cgprsCgTariffTimeTable. The value 0 indicates that no new rows can be created. Otherwise, it is recommended that values are assigned contiguously, starting from 1. Algorithm for Tariff Time creation by a Manager: done = false while done == false begin index = GET (cgprsCgTariffTimeNextIndex.0) if ( index == 0 ) break; SET (cgprsCgTariffTimeNextIndex.0=index) && SET(cgprsCgTariffTimeRowStatus.index=createAndGo) if (set failed) done = false else done = true end.")
_CgprsCgTariffTimeTable_Object = MibTable
cgprsCgTariffTimeTable = _CgprsCgTariffTimeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 21)
)
if mibBuilder.loadTexts:
    cgprsCgTariffTimeTable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgTariffTimeTable.setDescription("The tariff time table. The tariff time table contains all currently configured tariff times on the GGSN")
_CgprsCgTariffTimeEntry_Object = MibTableRow
cgprsCgTariffTimeEntry = _CgprsCgTariffTimeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 21, 1)
)
cgprsCgTariffTimeEntry.setIndexNames(
    (0, "CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeIndex"),
)
if mibBuilder.loadTexts:
    cgprsCgTariffTimeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgTariffTimeEntry.setDescription("A description of a tariff time entry. An entry is created whenever a tariff time is configured. When the GPRS tariffs time is reached, a container will be attached to the G-CDR for the user. A new entry cannot be created in this table when the table is full.")
_CgprsCgTariffTimeIndex_Type = Unsigned32
_CgprsCgTariffTimeIndex_Object = MibTableColumn
cgprsCgTariffTimeIndex = _CgprsCgTariffTimeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 21, 1, 1),
    _CgprsCgTariffTimeIndex_Type()
)
cgprsCgTariffTimeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgprsCgTariffTimeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgTariffTimeIndex.setDescription("An arbitrary non-zero integer value uniquely identifying each charging tariff time.")
_CgprsCgTariffTimeRowStatus_Type = RowStatus
_CgprsCgTariffTimeRowStatus_Object = MibTableColumn
cgprsCgTariffTimeRowStatus = _CgprsCgTariffTimeRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 21, 1, 2),
    _CgprsCgTariffTimeRowStatus_Type()
)
cgprsCgTariffTimeRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgTariffTimeRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgTariffTimeRowStatus.setDescription("This object is used to create a new row or delete an existing row in this table. The objects in this table can't be modified if the value of this object is 'active'.RowStatus options 'notInService' and 'createAndWait' are not supported.")


class _CgprsCgTariffTimeHour_Type(Unsigned32):
    """Custom type cgprsCgTariffTimeHour based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 23),
    )


_CgprsCgTariffTimeHour_Type.__name__ = "Unsigned32"
_CgprsCgTariffTimeHour_Object = MibTableColumn
cgprsCgTariffTimeHour = _CgprsCgTariffTimeHour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 21, 1, 3),
    _CgprsCgTariffTimeHour_Type()
)
cgprsCgTariffTimeHour.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgTariffTimeHour.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgTariffTimeHour.setUnits("hours")
if mibBuilder.loadTexts:
    cgprsCgTariffTimeHour.setDescription("Specifies the hours part of GPRS tariffs time.")


class _CgprsCgTariffTimeMin_Type(Unsigned32):
    """Custom type cgprsCgTariffTimeMin based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 59),
    )


_CgprsCgTariffTimeMin_Type.__name__ = "Unsigned32"
_CgprsCgTariffTimeMin_Object = MibTableColumn
cgprsCgTariffTimeMin = _CgprsCgTariffTimeMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 21, 1, 4),
    _CgprsCgTariffTimeMin_Type()
)
cgprsCgTariffTimeMin.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgTariffTimeMin.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgTariffTimeMin.setUnits("minutes")
if mibBuilder.loadTexts:
    cgprsCgTariffTimeMin.setDescription("Specifies the minutes part of GPRS tariffs time.")


class _CgprsCgTariffTimeSec_Type(Unsigned32):
    """Custom type cgprsCgTariffTimeSec based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 59),
    )


_CgprsCgTariffTimeSec_Type.__name__ = "Unsigned32"
_CgprsCgTariffTimeSec_Object = MibTableColumn
cgprsCgTariffTimeSec = _CgprsCgTariffTimeSec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 21, 1, 5),
    _CgprsCgTariffTimeSec_Type()
)
cgprsCgTariffTimeSec.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgTariffTimeSec.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgTariffTimeSec.setUnits("seconds")
if mibBuilder.loadTexts:
    cgprsCgTariffTimeSec.setDescription("Specifies the seconds part of GPRS tariffs time.")
_CgprsCgGatewayTable_Object = MibTable
cgprsCgGatewayTable = _CgprsCgGatewayTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 22)
)
if mibBuilder.loadTexts:
    cgprsCgGatewayTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgGatewayTable.setDescription("Charging gateway table. The table contains a list of charging gateways. A charging gateway contains databases to store the collected G-CDRs for billing purposes. cgprsCgGatewayTable only stores information about the global default charging gateway group. However, either of global default charing gateway or charging gateway 1-29 can be used under an APN. This table is deprecated by cgprsCgGatewayIpTable.")
_CgprsCgGatewayEntry_Object = MibTableRow
cgprsCgGatewayEntry = _CgprsCgGatewayEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 22, 1)
)
cgprsCgGatewayEntry.setIndexNames(
    (0, "CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayIndex"),
)
if mibBuilder.loadTexts:
    cgprsCgGatewayEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgGatewayEntry.setDescription("A conceptual row in the cgprsCgGatewayTable.")


class _CgprsCgGatewayIndex_Type(Integer32):
    """Custom type cgprsCgGatewayIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 3),
    )


_CgprsCgGatewayIndex_Type.__name__ = "Integer32"
_CgprsCgGatewayIndex_Object = MibTableColumn
cgprsCgGatewayIndex = _CgprsCgGatewayIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 22, 1, 1),
    _CgprsCgGatewayIndex_Type()
)
cgprsCgGatewayIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgprsCgGatewayIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgGatewayIndex.setDescription("An unique identifier for the CG.")
_CgprsCgGatewayAddrType_Type = InetAddressType
_CgprsCgGatewayAddrType_Object = MibTableColumn
cgprsCgGatewayAddrType = _CgprsCgGatewayAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 22, 1, 2),
    _CgprsCgGatewayAddrType_Type()
)
cgprsCgGatewayAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgGatewayAddrType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgGatewayAddrType.setDescription("This object indicates the type of Internet address given in cgprsCgGatewayAddr.")
_CgprsCgGatewayAddr_Type = InetAddress
_CgprsCgGatewayAddr_Object = MibTableColumn
cgprsCgGatewayAddr = _CgprsCgGatewayAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 22, 1, 3),
    _CgprsCgGatewayAddr_Type()
)
cgprsCgGatewayAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgGatewayAddr.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgGatewayAddr.setDescription("The IP address that is used to uniquely identify the CG.")
_CgprsCgGatewayRowStatus_Type = RowStatus
_CgprsCgGatewayRowStatus_Object = MibTableColumn
cgprsCgGatewayRowStatus = _CgprsCgGatewayRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 22, 1, 4),
    _CgprsCgGatewayRowStatus_Type()
)
cgprsCgGatewayRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgGatewayRowStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgGatewayRowStatus.setDescription("This object is used to create a new row or delete an existing row in this table. To create a row, set this object to 'createAndGo'. cgprsCgGatewayAddrType and cgprsCgGatewayAddr are the mandatory objects in a create request. To delete a row, set this object to 'destroy'.")


class _CgprsCgOperStatus_Type(Integer32):
    """Custom type cgprsCgOperStatus based on Integer32"""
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
        *(("undefined", 1),
          ("active", 2),
          ("standby", 3))
    )


_CgprsCgOperStatus_Type.__name__ = "Integer32"
_CgprsCgOperStatus_Object = MibTableColumn
cgprsCgOperStatus = _CgprsCgOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 22, 1, 5),
    _CgprsCgOperStatus_Type()
)
cgprsCgOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgOperStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgOperStatus.setDescription("This object is used to indicate whether the configured CG is active(2) or standby(3).The object will return undefined(1) when its not used either as active(2) or standby(3).")


class _CgprsCgLinkState_Type(Integer32):
    """Custom type cgprsCgLinkState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("on", 1),
          ("off", 2),
          ("pending", 3))
    )


_CgprsCgLinkState_Type.__name__ = "Integer32"
_CgprsCgLinkState_Object = MibTableColumn
cgprsCgLinkState = _CgprsCgLinkState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 22, 1, 6),
    _CgprsCgLinkState_Type()
)
cgprsCgLinkState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgLinkState.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgLinkState.setDescription("This object is used to indicate the reachability of the CG. If the CG is reachable then this object is set to 'on'. When the CG is not reachable but the GGSN tries to establish a connection then the object will be set to 'pending' state. When the CG is not reachable then the value returned for this object will be 'off'.")


class _CgprsCgClearCdrPartialCdr_Type(Integer32):
    """Custom type cgprsCgClearCdrPartialCdr based on Integer32"""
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
        *(("closeCdr", 1),
          ("canCloseCdr", 2),
          ("cannotCloseCdr", 3),
          ("closingCdr", 4))
    )


_CgprsCgClearCdrPartialCdr_Type.__name__ = "Integer32"
_CgprsCgClearCdrPartialCdr_Object = MibScalar
cgprsCgClearCdrPartialCdr = _CgprsCgClearCdrPartialCdr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 23),
    _CgprsCgClearCdrPartialCdr_Type()
)
cgprsCgClearCdrPartialCdr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgClearCdrPartialCdr.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgClearCdrPartialCdr.setDescription("This object is used to close all existing CDRs, transfer them to the CG and open new partial CDRs for any existing PDP contexts. closeCdr - close all existing CDRs. canCloseCdr - CDRs can be closed. This object can be set to 'closeCdr' only when it is in 'canCloseCdr' state. cannotCloseCdr - CDRs cannot be closed. closingCdr - CDRs are being closed.")


class _CgprsCgSgsnChangeLimit_Type(Unsigned32):
    """Custom type cgprsCgSgsnChangeLimit based on Unsigned32"""
    defaultValue = 15

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_CgprsCgSgsnChangeLimit_Type.__name__ = "Unsigned32"
_CgprsCgSgsnChangeLimit_Object = MibScalar
cgprsCgSgsnChangeLimit = _CgprsCgSgsnChangeLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 24),
    _CgprsCgSgsnChangeLimit_Type()
)
cgprsCgSgsnChangeLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgSgsnChangeLimit.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgSgsnChangeLimit.setDescription("This object denotes the maximum number of SGSN changes that will trigger the closure of G-CDR or partial record. When the maximum number is reached, the record is closed and a new partial record is opened. When the value is zero, then for every SGSN change, the G-CDR or partial record is closed. This object is deprecated by cgprsCgCdrSgsnChangeLimit.")


class _CgprsCgCdrSgsnChangeLimit_Type(Integer32):
    """Custom type cgprsCgCdrSgsnChangeLimit based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 15),
    )


_CgprsCgCdrSgsnChangeLimit_Type.__name__ = "Integer32"
_CgprsCgCdrSgsnChangeLimit_Object = MibScalar
cgprsCgCdrSgsnChangeLimit = _CgprsCgCdrSgsnChangeLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 25),
    _CgprsCgCdrSgsnChangeLimit_Type()
)
cgprsCgCdrSgsnChangeLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgCdrSgsnChangeLimit.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCdrSgsnChangeLimit.setDescription("This object denotes the maximum number of SGSN changes that will trigger the closure of G-CDR or partial record. When the maximum number is reached, the record is closed and a new partial record is opened. When the value is zero, then for every SGSN change, the G-CDR or partial record is closed. If the value of object is set to '-1', then the number of SGSN changes is not associated with the closure of G-CDR or creation/closure of partial record.")


class _CgprsCgRelease_Type(Integer32):
    """Custom type cgprsCgRelease based on Integer32"""
    defaultValue = 2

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
        *(("release98", 1),
          ("release99", 2),
          ("release4", 3),
          ("release5", 4))
    )


_CgprsCgRelease_Type.__name__ = "Integer32"
_CgprsCgRelease_Object = MibScalar
cgprsCgRelease = _CgprsCgRelease_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 26),
    _CgprsCgRelease_Type()
)
cgprsCgRelease.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgRelease.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgRelease.setReference("3G TS 32.015 V3.2.0, Release99 Charging. GSM 12.15 V7.4.0, Release98 GPRS Charging. 3GPP TS 32.215.")
if mibBuilder.loadTexts:
    cgprsCgRelease.setDescription("This object specifies the release specific parameters that needs to be used when communicating with the CG. for eg: Qos Profile Info, Charging Characteristics field, etc., This object also defines the charging release to enable the CRs implemented in GGSN version 5.0 (GGSN version is defined in cGgsnVersion in CISCO-GGSN-MIB, which is out of scope of this MIB). 'release98' - No behavior change in GGSN 5.0. 'release99' - From the baseline support of R99 that we already have in GGSN4.0, add support of 32.015 CR 032 with the latest (Data Record Format Version) of 32.015 v3.10.0. 'release4' or 'release5' - From the baseline support of R99 in GGSN 5.0, add 32.215 CR 002 and Charging Characteristics Selection Mode.")


class _CgprsCgGtpShortHeaderEnable_Type(TruthValue):
    """Custom type cgprsCgGtpShortHeaderEnable based on TruthValue"""
    defaultValue = 2


_CgprsCgGtpShortHeaderEnable_Type.__name__ = "TruthValue"
_CgprsCgGtpShortHeaderEnable_Object = MibScalar
cgprsCgGtpShortHeaderEnable = _CgprsCgGtpShortHeaderEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 27),
    _CgprsCgGtpShortHeaderEnable_Type()
)
cgprsCgGtpShortHeaderEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgGtpShortHeaderEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGtpShortHeaderEnable.setDescription("This object enables the GGSN to use the 6-byte GTP short header for charging transactions. This object cannot be toggled when there are pending CDR's.")


class _CgprsCgTransFormNumRespEnable_Type(TruthValue):
    """Custom type cgprsCgTransFormNumRespEnable based on TruthValue"""
    defaultValue = 2


_CgprsCgTransFormNumRespEnable_Type.__name__ = "TruthValue"
_CgprsCgTransFormNumRespEnable_Object = MibScalar
cgprsCgTransFormNumRespEnable = _CgprsCgTransFormNumRespEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 28),
    _CgprsCgTransFormNumRespEnable_Type()
)
cgprsCgTransFormNumRespEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgTransFormNumRespEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgTransFormNumRespEnable.setDescription("When this object is set to 'true', the data record transfer response IE uses the one octet format which contains the number of records responded. When set to 'false', it uses the 2-octet format and it contains the length of this IE. This object cannot be toggled when there are active MS sessions on the GGSN.")


class _CgprsCgContainerTimeLimit_Type(Unsigned32):
    """Custom type cgprsCgContainerTimeLimit based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(5, 4294967295),
    )


_CgprsCgContainerTimeLimit_Type.__name__ = "Unsigned32"
_CgprsCgContainerTimeLimit_Object = MibScalar
cgprsCgContainerTimeLimit = _CgprsCgContainerTimeLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 29),
    _CgprsCgContainerTimeLimit_Type()
)
cgprsCgContainerTimeLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgContainerTimeLimit.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgContainerTimeLimit.setUnits("seconds")
if mibBuilder.loadTexts:
    cgprsCgContainerTimeLimit.setReference("3GPP; Technical Specification Group Services and System Aspects; Telecommunication Management; Charging and billing; GSM call and event data for the Packet Switched (PS) domain (Release 1999); 3GPP TS 32.015")
if mibBuilder.loadTexts:
    cgprsCgContainerTimeLimit.setDescription("A G-CDR is used to collect charging information related to the packet data information for a GPRS mobile in the GGSN.The List of Traffic Data Volumes attribute of the G-CDR consists of a set of containers, that can be closed on certain trigers conditions like, - Data volume limit - Time duration limit - Maximum number of change condition limit This object when set to some non-zero time value, enables the G-CDR updation when the time limit is reached.")
_CgprsCgProfileTable_Object = MibTable
cgprsCgProfileTable = _CgprsCgProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30)
)
if mibBuilder.loadTexts:
    cgprsCgProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileTable.setDescription("Charging characteristics is a parameter introduced in Release 99.Charging Characteristics allows the operator to apply different charging methods on a per PDP basis. Charging Characteristics is a 2-octet parameter: The first 4 bits of the first octet, the 'P' bits, is called the charging profile index. It specifies up to 16 different charging profiles. The remaining bits, the 'B' bits, can be used to further characterize the Charging behavior. Charging characteristics can be received from the SGSN as an IE in the create PDP request message or from locally defined defaults. There can be local default at the access-point or GGSN levels. At either level, there may be also different defaults for home, roaming, visiting subscribers, etc. This table allows to create a charging profile and define all the characteristics for that profile. This profile will be mapped to some APN.")
_CgprsCgProfileEntry_Object = MibTableRow
cgprsCgProfileEntry = _CgprsCgProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1)
)
cgprsCgProfileEntry.setIndexNames(
    (0, "CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileNum"),
)
if mibBuilder.loadTexts:
    cgprsCgProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileEntry.setDescription("An entry is created for each charging profile, with the characteristics of the charging being configured, it has some default characteristics when not configured.")


class _CgprsCgProfileNum_Type(Unsigned32):
    """Custom type cgprsCgProfileNum based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CgprsCgProfileNum_Type.__name__ = "Unsigned32"
_CgprsCgProfileNum_Object = MibTableColumn
cgprsCgProfileNum = _CgprsCgProfileNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 1),
    _CgprsCgProfileNum_Type()
)
cgprsCgProfileNum.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgprsCgProfileNum.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileNum.setDescription("This object is the charging profile index. This object represents the 'P' bits in charging characteristics.")
_CgprsCgProfileRowStatus_Type = RowStatus
_CgprsCgProfileRowStatus_Object = MibTableColumn
cgprsCgProfileRowStatus = _CgprsCgProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 2),
    _CgprsCgProfileRowStatus_Type()
)
cgprsCgProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileRowStatus.setDescription("This object is used to create a new row or delete an existing row in this table. To create a row, set this object to 'createAndGo'. To delete a row, set this object to 'destroy'. Only these two values 'createAndGo' and 'destroy' will be accepted. The table objects can be modified, when the RowStatus (cgprsCgProfileRowStatus) is active.")


class _CgprsCgProfileDesc_Type(SnmpAdminString):
    """Custom type cgprsCgProfileDesc based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 99),
    )


_CgprsCgProfileDesc_Type.__name__ = "SnmpAdminString"
_CgprsCgProfileDesc_Object = MibTableColumn
cgprsCgProfileDesc = _CgprsCgProfileDesc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 3),
    _CgprsCgProfileDesc_Type()
)
cgprsCgProfileDesc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileDesc.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileDesc.setDescription("This object is used to describe this profile.")


class _CgprsCgProfileCategory_Type(Integer32):
    """Custom type cgprsCgProfileCategory based on Integer32"""
    defaultValue = 3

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
        *(("hotRate", 0),
          ("flat", 1),
          ("prepaid", 2),
          ("normal", 3))
    )


_CgprsCgProfileCategory_Type.__name__ = "Integer32"
_CgprsCgProfileCategory_Object = MibTableColumn
cgprsCgProfileCategory = _CgprsCgProfileCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 4),
    _CgprsCgProfileCategory_Type()
)
cgprsCgProfileCategory.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileCategory.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileCategory.setReference("3GPP TS 32.215 V5.5.0 (2003-12), section 5.6")
if mibBuilder.loadTexts:
    cgprsCgProfileCategory.setDescription("This object defines the charging profile category. hotRate(0) - Charging by hot billing. flat(1) - Flat rate charging. prepaid(2) - Prepaid charging. normal(3) - Normal charging.")


class _CgprsCgProfileCdrSuppress_Type(TruthValue):
    """Custom type cgprsCgProfileCdrSuppress based on TruthValue"""
    defaultValue = 2


_CgprsCgProfileCdrSuppress_Type.__name__ = "TruthValue"
_CgprsCgProfileCdrSuppress_Object = MibTableColumn
cgprsCgProfileCdrSuppress = _CgprsCgProfileCdrSuppress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 5),
    _CgprsCgProfileCdrSuppress_Type()
)
cgprsCgProfileCdrSuppress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileCdrSuppress.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileCdrSuppress.setDescription("This object specifies the generation of CDRs. If set to 'true', there won't be any CDRs generated. If set to 'false', the CDRs will be generated.")


class _CgprsCgProfileVolumeLimit_Type(Unsigned32):
    """Custom type cgprsCgProfileVolumeLimit based on Unsigned32"""
    defaultValue = 1048576

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CgprsCgProfileVolumeLimit_Type.__name__ = "Unsigned32"
_CgprsCgProfileVolumeLimit_Object = MibTableColumn
cgprsCgProfileVolumeLimit = _CgprsCgProfileVolumeLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 6),
    _CgprsCgProfileVolumeLimit_Type()
)
cgprsCgProfileVolumeLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileVolumeLimit.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileVolumeLimit.setUnits("bytes")
if mibBuilder.loadTexts:
    cgprsCgProfileVolumeLimit.setDescription("This object specifies the volume limit at which the CDR updation has to take place.")


class _CgprsCgProfileVolumeLimitReset_Type(TruthValue):
    """Custom type cgprsCgProfileVolumeLimitReset based on TruthValue"""
    defaultValue = 2


_CgprsCgProfileVolumeLimitReset_Type.__name__ = "TruthValue"
_CgprsCgProfileVolumeLimitReset_Object = MibTableColumn
cgprsCgProfileVolumeLimitReset = _CgprsCgProfileVolumeLimitReset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 7),
    _CgprsCgProfileVolumeLimitReset_Type()
)
cgprsCgProfileVolumeLimitReset.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileVolumeLimitReset.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileVolumeLimitReset.setDescription("This object is used to reset the volume limit timer specified in cgprsCgProfileVolumeLimit when another trigger occurs. If set to 'true' the volume limit timer will be reset when another trigger such as duration limit occurs. If set to 'false', the volume timer will continue until it reaches the value set in cgprsCgProfileVolumeLimit.")


class _CgprsCgProfileDurLimit_Type(Unsigned32):
    """Custom type cgprsCgProfileDurLimit based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(5, 4294967295),
    )


_CgprsCgProfileDurLimit_Type.__name__ = "Unsigned32"
_CgprsCgProfileDurLimit_Object = MibTableColumn
cgprsCgProfileDurLimit = _CgprsCgProfileDurLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 8),
    _CgprsCgProfileDurLimit_Type()
)
cgprsCgProfileDurLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileDurLimit.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileDurLimit.setUnits("minutes")
if mibBuilder.loadTexts:
    cgprsCgProfileDurLimit.setDescription("This object specifies the time limit in which the CDR updation has to take place. The value '0' means no duration limit.")


class _CgprsCgProfileDurLimitReset_Type(TruthValue):
    """Custom type cgprsCgProfileDurLimitReset based on TruthValue"""
    defaultValue = 2


_CgprsCgProfileDurLimitReset_Type.__name__ = "TruthValue"
_CgprsCgProfileDurLimitReset_Object = MibTableColumn
cgprsCgProfileDurLimitReset = _CgprsCgProfileDurLimitReset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 9),
    _CgprsCgProfileDurLimitReset_Type()
)
cgprsCgProfileDurLimitReset.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileDurLimitReset.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileDurLimitReset.setDescription("This object is used to reset the duration limit timer specified in cgprsCgProfileDurLimit when another trigger occurs. If set to 'true' the duration limit timer will be reset when another trigger such as volume limit occurs. If set to 'false', the duration timer will continue until it reaches the value set in cgprsCgProfileDurLimit.")


class _CgprsCgProfileTariffTime_Type(TruthValue):
    """Custom type cgprsCgProfileTariffTime based on TruthValue"""
    defaultValue = 2


_CgprsCgProfileTariffTime_Type.__name__ = "TruthValue"
_CgprsCgProfileTariffTime_Object = MibTableColumn
cgprsCgProfileTariffTime = _CgprsCgProfileTariffTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 10),
    _CgprsCgProfileTariffTime_Type()
)
cgprsCgProfileTariffTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileTariffTime.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileTariffTime.setDescription("This object enables the tariff time for this profile.")


class _CgprsCgProfileSgsnChange_Type(Integer32):
    """Custom type cgprsCgProfileSgsnChange based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 15),
    )


_CgprsCgProfileSgsnChange_Type.__name__ = "Integer32"
_CgprsCgProfileSgsnChange_Object = MibTableColumn
cgprsCgProfileSgsnChange = _CgprsCgProfileSgsnChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 11),
    _CgprsCgProfileSgsnChange_Type()
)
cgprsCgProfileSgsnChange.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileSgsnChange.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileSgsnChange.setDescription("This object denotes the maximum number of SGSN changes that will trigger the closure of G-CDR or partial record. When the maximum number is reached, the record is closed and a new partial record is opened. When the value is zero, then for every SGSN change, the G-CDR or partial record is closed. The value '-1' indicates no sgsn change limit.")


class _CgprsCgProfileCdrSuppressPrepaid_Type(TruthValue):
    """Custom type cgprsCgProfileCdrSuppressPrepaid based on TruthValue"""
    defaultValue = 2


_CgprsCgProfileCdrSuppressPrepaid_Type.__name__ = "TruthValue"
_CgprsCgProfileCdrSuppressPrepaid_Object = MibTableColumn
cgprsCgProfileCdrSuppressPrepaid = _CgprsCgProfileCdrSuppressPrepaid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 12),
    _CgprsCgProfileCdrSuppressPrepaid_Type()
)
cgprsCgProfileCdrSuppressPrepaid.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileCdrSuppressPrepaid.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileCdrSuppressPrepaid.setDescription("This object specifies the suppression of CDRs for prepaid. This object can be set to 'true' only when the object cgprsCgProfileCdrSuppress is set to 'false'. If set to 'true', there won't be any CDRs generated for prepaid users. If set to 'false', the CDRs will be generated for prepaid users.")
_CgprsCgProfileContentDccaProfile_Type = SnmpAdminString
_CgprsCgProfileContentDccaProfile_Object = MibTableColumn
cgprsCgProfileContentDccaProfile = _CgprsCgProfileContentDccaProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 13),
    _CgprsCgProfileContentDccaProfile_Type()
)
cgprsCgProfileContentDccaProfile.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileContentDccaProfile.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgProfileContentDccaProfile.setDescription("This object specifies a DCCA client to use to communicate with a DCCA server in a GGSN charging profile. The profile name is the DCCA profile name (cGgsnSADccaProfileName) which is present in CISCO-GGSN-SERVICE-AWARE-MIB and it's outside the scope of this MIB. The presence of the object in this table indicates online billing is required. Therefore, regardless of whether a subscriber is prepaid or postpaid, the GGSN will contact the DCCA server if this object is set. If the user is to be treated as a postpaid user, the server returns X and the user is treated as a postpaid user. If this object is not set to valid value, then users using the charging profile will be treated as postpaid (offline billing).")


class _CgprsCgProfileContentPostTime_Type(Unsigned32):
    """Custom type cgprsCgProfileContentPostTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(300, 4294967295),
    )


_CgprsCgProfileContentPostTime_Type.__name__ = "Unsigned32"
_CgprsCgProfileContentPostTime_Object = MibTableColumn
cgprsCgProfileContentPostTime = _CgprsCgProfileContentPostTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 14),
    _CgprsCgProfileContentPostTime_Type()
)
cgprsCgProfileContentPostTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileContentPostTime.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileContentPostTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cgprsCgProfileContentPostTime.setDescription("This object specifies a trigger condition for postpaid users in this charging profile, the time duration limit that when exceeded causes the GGSN to collect upstream and downstream traffic byte counts and close and update the G-CDR for a particular PDP context.")


class _CgprsCgProfileContentPostValTime_Type(Unsigned32):
    """Custom type cgprsCgProfileContentPostValTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(900, 4294967295),
    )


_CgprsCgProfileContentPostValTime_Type.__name__ = "Unsigned32"
_CgprsCgProfileContentPostValTime_Object = MibTableColumn
cgprsCgProfileContentPostValTime = _CgprsCgProfileContentPostValTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 15),
    _CgprsCgProfileContentPostValTime_Type()
)
cgprsCgProfileContentPostValTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileContentPostValTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgProfileContentPostValTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cgprsCgProfileContentPostValTime.setDescription("This object specifies the validity timeout for this postpaid users in this charging profile. By default, the time and volume quota for postpaid has no validity timeout. If it is configured, it applies to both time based or volume based quota. This object is deprecated by cgprsCgProfileContentPostValidityTime")


class _CgprsCgProfileContentPostVolume_Type(Unsigned32):
    """Custom type cgprsCgProfileContentPostVolume based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CgprsCgProfileContentPostVolume_Type.__name__ = "Unsigned32"
_CgprsCgProfileContentPostVolume_Object = MibTableColumn
cgprsCgProfileContentPostVolume = _CgprsCgProfileContentPostVolume_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 16),
    _CgprsCgProfileContentPostVolume_Type()
)
cgprsCgProfileContentPostVolume.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileContentPostVolume.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileContentPostVolume.setUnits("bytes")
if mibBuilder.loadTexts:
    cgprsCgProfileContentPostVolume.setDescription("This object specifies a trigger condition for postpaid users in this charging profile, the maximum number of bytes that the GGSN maintains across all containers for a particular PDP context before closing and updating the G-CDR.")
_CgprsCgProfileContentRulebaseId_Type = SnmpAdminString
_CgprsCgProfileContentRulebaseId_Object = MibTableColumn
cgprsCgProfileContentRulebaseId = _CgprsCgProfileContentRulebaseId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 17),
    _CgprsCgProfileContentRulebaseId_Type()
)
cgprsCgProfileContentRulebaseId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileContentRulebaseId.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileContentRulebaseId.setDescription("This object sets the rulebase ID for this charging profile. Rulebases contain the rules for defining categories of traffic, categories on which decisions such as whether to allow or disallow traffic, and how to measure the traffic, are based. The GGSN maps Diameter Rulebase IDs to CSG billing plans. The rulebase value presented in a RADIUS Access Accept message overrides the default rulebase ID configured in the charging profile. A rulebase ID received in a CCA initial message from a DCCA server overrides the Rulebase ID received from the RADIUS server and the default rulebase ID configured in a charging profile.")


class _CgprsCgProfileContentPostQosChange_Type(TruthValue):
    """Custom type cgprsCgProfileContentPostQosChange based on TruthValue"""
    defaultValue = 2


_CgprsCgProfileContentPostQosChange_Type.__name__ = "TruthValue"
_CgprsCgProfileContentPostQosChange_Object = MibTableColumn
cgprsCgProfileContentPostQosChange = _CgprsCgProfileContentPostQosChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 18),
    _CgprsCgProfileContentPostQosChange_Type()
)
cgprsCgProfileContentPostQosChange.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileContentPostQosChange.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileContentPostQosChange.setDescription("This object when set to 'true' enables the trigger for QoS change for postpaid users using this charging profile. The change in QoS causes GGSN to close the G-CDR for a particular PDP context and generate the service record for each service.")


class _CgprsCgProfileContentPostSgsnChange_Type(TruthValue):
    """Custom type cgprsCgProfileContentPostSgsnChange based on TruthValue"""
    defaultValue = 2


_CgprsCgProfileContentPostSgsnChange_Type.__name__ = "TruthValue"
_CgprsCgProfileContentPostSgsnChange_Object = MibTableColumn
cgprsCgProfileContentPostSgsnChange = _CgprsCgProfileContentPostSgsnChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 19),
    _CgprsCgProfileContentPostSgsnChange_Type()
)
cgprsCgProfileContentPostSgsnChange.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileContentPostSgsnChange.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileContentPostSgsnChange.setDescription("This object when set to 'true' enables the trigger for SGSN change for postpaid users using this charging profile. The SGSN address is added to the SGSN list in the context G-CDR. When the SGSN limit is reached, the G-CDR is closed. Current SGSN address is written into the CDR, when the cgprsCgRelease value is 'release4' or above, and service record is generated.")


class _CgprsCgProfileContentPostRatChange_Type(TruthValue):
    """Custom type cgprsCgProfileContentPostRatChange based on TruthValue"""
    defaultValue = 2


_CgprsCgProfileContentPostRatChange_Type.__name__ = "TruthValue"
_CgprsCgProfileContentPostRatChange_Object = MibTableColumn
cgprsCgProfileContentPostRatChange = _CgprsCgProfileContentPostRatChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 20),
    _CgprsCgProfileContentPostRatChange_Type()
)
cgprsCgProfileContentPostRatChange.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileContentPostRatChange.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileContentPostRatChange.setDescription("This object when set to 'true' enables the trigger for RAT change for postpaid users using this charging profile. This object can be set to 'true' only when the object cgprsCgServiceRecordIncludeRat is 'true'. When a RAT change is received, the G-CDR is closed. The new RAT value is written into the new G-CDR and service record is is generated with the new RAT value.")


class _CgprsCgProfileContentPostPlmnChange_Type(TruthValue):
    """Custom type cgprsCgProfileContentPostPlmnChange based on TruthValue"""
    defaultValue = 2


_CgprsCgProfileContentPostPlmnChange_Type.__name__ = "TruthValue"
_CgprsCgProfileContentPostPlmnChange_Object = MibTableColumn
cgprsCgProfileContentPostPlmnChange = _CgprsCgProfileContentPostPlmnChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 21),
    _CgprsCgProfileContentPostPlmnChange_Type()
)
cgprsCgProfileContentPostPlmnChange.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileContentPostPlmnChange.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileContentPostPlmnChange.setDescription("This object when set to 'true' enables the trigger for PLMN change for postpaid users using this charging profile. When enabled, the current PLMN-ID is always written into the service-record. If none is received in the PDP create/update request, a value of zero is written into the service-record. This object can be set to 'true' only when the object cgprsCgServiceRecordIncludePlmn is 'true'. When a PLMN-ID change is received, the G-CDR is closed. A new service-record is generated and the new PLMN-ID is written into the new service-record.")


class _CgprsCgProfileStorageType_Type(StorageType):
    """Custom type cgprsCgProfileStorageType based on StorageType"""
    defaultValue = 3


_CgprsCgProfileStorageType_Type.__name__ = "StorageType"
_CgprsCgProfileStorageType_Object = MibTableColumn
cgprsCgProfileStorageType = _CgprsCgProfileStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 22),
    _CgprsCgProfileStorageType_Type()
)
cgprsCgProfileStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")


class _CgprsCgProfileContentPostValidityTime_Type(Unsigned32):
    """Custom type cgprsCgProfileContentPostValidityTime based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(900, 4294967295),
    )


_CgprsCgProfileContentPostValidityTime_Type.__name__ = "Unsigned32"
_CgprsCgProfileContentPostValidityTime_Object = MibTableColumn
cgprsCgProfileContentPostValidityTime = _CgprsCgProfileContentPostValidityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 23),
    _CgprsCgProfileContentPostValidityTime_Type()
)
cgprsCgProfileContentPostValidityTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileContentPostValidityTime.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileContentPostValidityTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cgprsCgProfileContentPostValidityTime.setDescription("This object specifies the validity timeout for this postpaid users in this charging profile. By default, the time and volume quota for postpaid has no validity timeout. If it is configured, it applies to both time based or volume based quota. The valid range of this object is from 900 to 4294967295, and the value 0 indicates that the validity timeout is not configured.")


class _CgprsCgProfileContentPostUserLocChange_Type(TruthValue):
    """Custom type cgprsCgProfileContentPostUserLocChange based on TruthValue"""
    defaultValue = 2


_CgprsCgProfileContentPostUserLocChange_Type.__name__ = "TruthValue"
_CgprsCgProfileContentPostUserLocChange_Object = MibTableColumn
cgprsCgProfileContentPostUserLocChange = _CgprsCgProfileContentPostUserLocChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 24),
    _CgprsCgProfileContentPostUserLocChange_Type()
)
cgprsCgProfileContentPostUserLocChange.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileContentPostUserLocChange.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileContentPostUserLocChange.setDescription("This object when set to 'true' enables the trigger for user location change for postpaid users using this charging profile. When the trigger is enabled and a user location change is received, the G-CDR is closed. A new service-record is generated and the new user location information is written into the new service-record. This object can be set to 'true' only when the object cgprsCgServiceRecordIncludeUserLocInfo is 'true'.")


class _CgprsCgProfileScdrEnable_Type(TruthValue):
    """Custom type cgprsCgProfileScdrEnable based on TruthValue"""
    defaultValue = 2


_CgprsCgProfileScdrEnable_Type.__name__ = "TruthValue"
_CgprsCgProfileScdrEnable_Object = MibTableColumn
cgprsCgProfileScdrEnable = _CgprsCgProfileScdrEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 30, 1, 25),
    _CgprsCgProfileScdrEnable_Type()
)
cgprsCgProfileScdrEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileScdrEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileScdrEnable.setDescription("This object specifies whether the SGW CDR generation is enabled or disabled, for the sessions in SPGW mode. When set to 'true' SGW mode CDR generation is enabled. when set to 'false' SGW mode CDR generation is Disabled. By default the value of this object is 'false'.")
_CgprsCgProfileMapTable_Object = MibTable
cgprsCgProfileMapTable = _CgprsCgProfileMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 31)
)
if mibBuilder.loadTexts:
    cgprsCgProfileMapTable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileMapTable.setDescription("This table maintains the default charging profile mappings. The profile set in cgprsCgProfileTable will be mapped to the default profile table. Only one mapping to the type of MS can be present. This is a static table which contains only four entries, each for a category.")
_CgprsCgProfileMapEntry_Object = MibTableRow
cgprsCgProfileMapEntry = _CgprsCgProfileMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 31, 1)
)
cgprsCgProfileMapEntry.setIndexNames(
    (0, "CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileMapCategory"),
)
if mibBuilder.loadTexts:
    cgprsCgProfileMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileMapEntry.setDescription("Entry for each category (all, home, visiting and roamer) exists, which has the profile number and override condition.")


class _CgprsCgProfileMapCategory_Type(Integer32):
    """Custom type cgprsCgProfileMapCategory based on Integer32"""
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
        *(("any", 1),
          ("home", 2),
          ("roaming", 3),
          ("visitor", 4))
    )


_CgprsCgProfileMapCategory_Type.__name__ = "Integer32"
_CgprsCgProfileMapCategory_Object = MibTableColumn
cgprsCgProfileMapCategory = _CgprsCgProfileMapCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 31, 1, 1),
    _CgprsCgProfileMapCategory_Type()
)
cgprsCgProfileMapCategory.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgprsCgProfileMapCategory.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileMapCategory.setDescription("This object defines the category in which the MS falls into.")


class _CgprsCgProfileMapNum_Type(Integer32):
    """Custom type cgprsCgProfileMapNum based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CgprsCgProfileMapNum_Type.__name__ = "Integer32"
_CgprsCgProfileMapNum_Object = MibTableColumn
cgprsCgProfileMapNum = _CgprsCgProfileMapNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 31, 1, 2),
    _CgprsCgProfileMapNum_Type()
)
cgprsCgProfileMapNum.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgProfileMapNum.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgProfileMapNum.setDescription("This object represents the profile number which is created using cgprsCgProfileTable. This object holds the valid value represented by cgprsCgProfileNum. The profile number 0 cannot be created or deleted using cgprsCgProfileTable. It's created using the other configuration objects cgprsCgContainerVolThresh, cgprsCgCdrSgsnChangeLimit, cgprsCgContainerTimeLimit. This object is deprecated by cgprsCgProfileMapNumber.")


class _CgprsCgProfileMapOverride_Type(TruthValue):
    """Custom type cgprsCgProfileMapOverride based on TruthValue"""
    defaultValue = 2


_CgprsCgProfileMapOverride_Type.__name__ = "TruthValue"
_CgprsCgProfileMapOverride_Object = MibTableColumn
cgprsCgProfileMapOverride = _CgprsCgProfileMapOverride_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 31, 1, 3),
    _CgprsCgProfileMapOverride_Type()
)
cgprsCgProfileMapOverride.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgProfileMapOverride.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileMapOverride.setDescription("This object defines whether the profile set in cgprsCgProfileMapNum should override the value received from SGSN.")


class _CgprsCgProfileMapTrusted_Type(TruthValue):
    """Custom type cgprsCgProfileMapTrusted based on TruthValue"""
    defaultValue = 2


_CgprsCgProfileMapTrusted_Type.__name__ = "TruthValue"
_CgprsCgProfileMapTrusted_Object = MibTableColumn
cgprsCgProfileMapTrusted = _CgprsCgProfileMapTrusted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 31, 1, 4),
    _CgprsCgProfileMapTrusted_Type()
)
cgprsCgProfileMapTrusted.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgProfileMapTrusted.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileMapTrusted.setDescription("This object defines whether the profile for 'roaming', 'visitor' is a trusted. This object has no meaning when the value of the cgprsCgProfileMapCategory is 'all' or 'home'. If this object is set to 'true' and cgprsCgProfileMapCategory is 'roaming', then this profile will be the default profile for trusted roamer. If set to 'false', then it's just a roamer. If this object is set to 'true' and cgprsCgProfileMapCategory is 'visitor', then this profile will be the default profile for trusted visitor. If set to 'false', then it's just a roamer.")


class _CgprsCgProfileMapNumber_Type(Integer32):
    """Custom type cgprsCgProfileMapNumber based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 65535),
    )


_CgprsCgProfileMapNumber_Type.__name__ = "Integer32"
_CgprsCgProfileMapNumber_Object = MibTableColumn
cgprsCgProfileMapNumber = _CgprsCgProfileMapNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 31, 1, 5),
    _CgprsCgProfileMapNumber_Type()
)
cgprsCgProfileMapNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgProfileMapNumber.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileMapNumber.setDescription("This object represents the profile number which is created using cgprsCgProfileTable. This object holds the valid value represented by cgprsCgProfileNum. The profile number 0 cannot be created or deleted using cgprsCgProfileTable. It's created using the other configuration objects cgprsCgContainerVolThresh, cgprsCgCdrSgsnChangeLimit, cgprsCgContainerTimeLimit. The value -1 for this object indicates that the default profile for the category is not configured.")


class _CgprsCgChargingCharReject_Type(TruthValue):
    """Custom type cgprsCgChargingCharReject based on TruthValue"""
    defaultValue = 2


_CgprsCgChargingCharReject_Type.__name__ = "TruthValue"
_CgprsCgChargingCharReject_Object = MibScalar
cgprsCgChargingCharReject = _CgprsCgChargingCharReject_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 32),
    _CgprsCgChargingCharReject_Type()
)
cgprsCgChargingCharReject.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgChargingCharReject.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgChargingCharReject.setDescription("This object defines whether the incoming PDP create request has to be rejected or accepted depending on the charging profile match. If in case a PDP create request comes in and if there is no matching profile configured and there is no overriding profile set, then if this object is set to 'false', the PDP will be accepted and the default profile will be applied to it. If this object is set to 'true', the PDP will be rejected if no matching profile in the create request or overriding profile is present.")


class _CgprsCgServiceMode_Type(Integer32):
    """Custom type cgprsCgServiceMode based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("operational", 1),
          ("maintenance", 2))
    )


_CgprsCgServiceMode_Type.__name__ = "Integer32"
_CgprsCgServiceMode_Object = MibScalar
cgprsCgServiceMode = _CgprsCgServiceMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 33),
    _CgprsCgServiceMode_Type()
)
cgprsCgServiceMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgServiceMode.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgServiceMode.setDescription("This object specifies the service mode for charging. The charging functions in the GGSN involve mainly collection/accumulation of CDRs and transmitting CDRs to the Charging Gateways. The charging service-mode function has no impact to the collection/accumulation of CDRs. The charging service mode function only involves the transmission of CDRs to the charging gateways. The charging service-mode has the following two states: 'operational' : Normal operation. 'maintenance' : In this state, transmission of CDRs to the charging gateways will not be performed; However, collection and accumulation of CDRs will continue as is done normally. The default charging service-mode state is 'in-service'(This mode is set with value as 'operational'). When the GGSN is in 'outOfService' mode set in cGgsnServiceMode, all the charging configurations will be allowed. In the system-init phase, the charging service mode CLI configs will not be handled. The handling of 'Redirecting Request', 'Node Alive' and charging gateway switchover mechanisms will not be performed while the charging is in maintenance mode. After the mode is changed to in-service, the messages in the pending queue will be sent towards the newly configured active charging gateway and the normal functions will continue from thereon. When switching between modes, traps will be generated using cgprsCgInServiceModeNotif and cgprsCgMaintenanceModeNotif. This object is deprecated by cgprsCgGroupServiceMode.")


class _CgprsCgPartialCdrGenEnable_Type(TruthValue):
    """Custom type cgprsCgPartialCdrGenEnable based on TruthValue"""
    defaultValue = 1


_CgprsCgPartialCdrGenEnable_Type.__name__ = "TruthValue"
_CgprsCgPartialCdrGenEnable_Object = MibScalar
cgprsCgPartialCdrGenEnable = _CgprsCgPartialCdrGenEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 34),
    _CgprsCgPartialCdrGenEnable_Type()
)
cgprsCgPartialCdrGenEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgPartialCdrGenEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgPartialCdrGenEnable.setDescription("A Primary CDR refers to the first CDR for a PDP. Subsequent CDR's, called secondary CDR's, will be opened when the primary CDR is closed by triggers like exceeding data volume limit, max number of charging condition changes, SGSN change, etc., A Partial CDR is such subsequent CDR in which some fields, like Access Point Name, PDP Type, etc., that cannot change during the life time of the PDP are not included. This object controls the generation of partial CDRs on GGSN. When set to 'true', partial CDR's are generated. When set to 'false', partial CDR's are not generated i.e., all the fields are sent in the CDR.")


class _CgprsCgSwitchOverPriority_Type(TruthValue):
    """Custom type cgprsCgSwitchOverPriority based on TruthValue"""
    defaultValue = 2


_CgprsCgSwitchOverPriority_Type.__name__ = "TruthValue"
_CgprsCgSwitchOverPriority_Object = MibScalar
cgprsCgSwitchOverPriority = _CgprsCgSwitchOverPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 35),
    _CgprsCgSwitchOverPriority_Type()
)
cgprsCgSwitchOverPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgSwitchOverPriority.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgSwitchOverPriority.setDescription("This object is used to enable the switch over priority mechanism. 'true' - If a higher priority CG comes up, it becomes the active CG. 'false' - If a higher priority CG comes up, the existing active CG continues to be active. This object is deprecated by cgprsCgGroupSwitchOverPriority.")


class _CgprsCgCharSelectionMode_Type(TruthValue):
    """Custom type cgprsCgCharSelectionMode based on TruthValue"""
    defaultValue = 2


_CgprsCgCharSelectionMode_Type.__name__ = "TruthValue"
_CgprsCgCharSelectionMode_Object = MibScalar
cgprsCgCharSelectionMode = _CgprsCgCharSelectionMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 36),
    _CgprsCgCharSelectionMode_Type()
)
cgprsCgCharSelectionMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgCharSelectionMode.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCharSelectionMode.setDescription("This object is used to add the charging characteristic selection mode in the CDR. 'true' - Charging characteristic selection mode will be added in the CDR. 'false' - Charging characteristic selection mode will not be added in the CDR.")


class _CgprsCgReconnect_Type(Integer32):
    """Custom type cgprsCgReconnect based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 600),
    )


_CgprsCgReconnect_Type.__name__ = "Integer32"
_CgprsCgReconnect_Object = MibScalar
cgprsCgReconnect = _CgprsCgReconnect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 37),
    _CgprsCgReconnect_Type()
)
cgprsCgReconnect.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgReconnect.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgReconnect.setUnits("minutes")
if mibBuilder.loadTexts:
    cgprsCgReconnect.setDescription("This object enables the charging reconnect feature. This feature when enabled, reconnects to the CG that is unreachable due to some transient network or link failures. It is only needed for CG using path protocoal as UDP and when the CG can only respond to echo but cannot send echo request. By default this feature is disabled.")


class _CgprsCgPtcEnable_Type(TruthValue):
    """Custom type cgprsCgPtcEnable based on TruthValue"""
    defaultValue = 2


_CgprsCgPtcEnable_Type.__name__ = "TruthValue"
_CgprsCgPtcEnable_Object = MibScalar
cgprsCgPtcEnable = _CgprsCgPtcEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 38),
    _CgprsCgPtcEnable_Type()
)
cgprsCgPtcEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgPtcEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgPtcEnable.setReference("GSM 12.15 version 7.6.0 Release 1998")
if mibBuilder.loadTexts:
    cgprsCgPtcEnable.setDescription("When this object is set, GGSN sends the Packet Transfer Command (PTC) IE in the CDR message. 'true' - send PTC IE with the CDR. The value in the IE will be 'Send Data Record Packet' if the object cgprsCgPtcPossiblyDupEnable is not set to 'true' and there is no condition of possibly duplicate scenario. 'false' - do not send PTC IE with the CDR. This object cannot be set to 'false' if the object cgprsCgPtcPossiblyDupEnable is set to 'true'.")


class _CgprsCgPtcPossiblyDupEnable_Type(TruthValue):
    """Custom type cgprsCgPtcPossiblyDupEnable based on TruthValue"""
    defaultValue = 2


_CgprsCgPtcPossiblyDupEnable_Type.__name__ = "TruthValue"
_CgprsCgPtcPossiblyDupEnable_Object = MibScalar
cgprsCgPtcPossiblyDupEnable = _CgprsCgPtcPossiblyDupEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 39),
    _CgprsCgPtcPossiblyDupEnable_Type()
)
cgprsCgPtcPossiblyDupEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgPtcPossiblyDupEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgPtcPossiblyDupEnable.setReference("GSM 12.15 version 7.6.0 Release 1998")
if mibBuilder.loadTexts:
    cgprsCgPtcPossiblyDupEnable.setDescription("This object is used to send possibly duplicated Data Record Packet. When the CDR packet is directed to a secondary CGF (by a CDR generating node) because the currently used CGF is not working or the CDR transfer is not working properly, then this Packet Transfer Command is used instead of the normal 'Send Data Record Packet'. This object has no meaning unless the object cgprsCgPtcEnable is set to 'true'. 'true' - send PTC IE with 'Possibly Duplicate Record' with the CDR when the possibly duplicate scenario occurs. 'false' - Do not set the PTC IE with 'Possibly Duplicate Record' even if possibly duplicate scenario occurs.")


class _CgprsCgCdrOptionServiceRecord_Type(Unsigned32):
    """Custom type cgprsCgCdrOptionServiceRecord based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CgprsCgCdrOptionServiceRecord_Type.__name__ = "Unsigned32"
_CgprsCgCdrOptionServiceRecord_Object = MibScalar
cgprsCgCdrOptionServiceRecord = _CgprsCgCdrOptionServiceRecord_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 40),
    _CgprsCgCdrOptionServiceRecord_Type()
)
cgprsCgCdrOptionServiceRecord.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionServiceRecord.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionServiceRecord.setDescription("G-CDRs contain information for part, or the entire duration, of a PDP context. The G-CDR includes information such as the subscriber (MSISDN, IMSI), APN used, QoS applied, SGSN ID (as the mobile access location), a time stamp and duration, data volume recorded separately for the upstream and downstream direction, and volume thresholds for intermediate CDR generation and tariff time switches. In addition to all of the above, additionally, enhanced G-CDRs contain a service-record part that contains the usage data of each service flow used by a PDP session (specified by category ID). For example, the upstream and downstream volume and duration is recorded per service flow. By default this feature is not enabled. The number specified is the maximum number of service records a G-CDR can contain before the G-CDR is closed and a partial G-CDR is opened.")


class _CgprsCgPartialCdrGenEnableAll_Type(TruthValue):
    """Custom type cgprsCgPartialCdrGenEnableAll based on TruthValue"""
    defaultValue = 2


_CgprsCgPartialCdrGenEnableAll_Type.__name__ = "TruthValue"
_CgprsCgPartialCdrGenEnableAll_Object = MibScalar
cgprsCgPartialCdrGenEnableAll = _CgprsCgPartialCdrGenEnableAll_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 41),
    _CgprsCgPartialCdrGenEnableAll_Type()
)
cgprsCgPartialCdrGenEnableAll.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgPartialCdrGenEnableAll.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgPartialCdrGenEnableAll.setDescription("This object when set to 'true' enables the GGSN to copy the SGSN list for charging release prior to release 4 (cgprsCgRelease). The SGSN change limit trigger specified in the object cgprsCgCdrSgsnChangeLimit has to be set as well. If this object is set to 'false'-current SGSN address may not be present in CDR. This object can be set to true only when the object cgprsCgPartialCdrGenEnable is set to 'true'.")


class _CgprsCgCdrOptionApn_Type(TruthValue):
    """Custom type cgprsCgCdrOptionApn based on TruthValue"""
    defaultValue = 1


_CgprsCgCdrOptionApn_Type.__name__ = "TruthValue"
_CgprsCgCdrOptionApn_Object = MibScalar
cgprsCgCdrOptionApn = _CgprsCgCdrOptionApn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 42),
    _CgprsCgCdrOptionApn_Type()
)
cgprsCgCdrOptionApn.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionApn.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionApn.setDescription("This object when set to 'true' includes real APN in the G-CDR and accounting records. If object is set to 'false'- Access Point Name is disabled in G-CDRs. The option cannot be disabed if the CHARGING_RELEASE is 98 or 99.")


class _CgprsCgCdrOptionVirtualApn_Type(TruthValue):
    """Custom type cgprsCgCdrOptionVirtualApn based on TruthValue"""
    defaultValue = 2


_CgprsCgCdrOptionVirtualApn_Type.__name__ = "TruthValue"
_CgprsCgCdrOptionVirtualApn_Object = MibScalar
cgprsCgCdrOptionVirtualApn = _CgprsCgCdrOptionVirtualApn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 43),
    _CgprsCgCdrOptionVirtualApn_Type()
)
cgprsCgCdrOptionVirtualApn.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionVirtualApn.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionVirtualApn.setDescription("This object when set to 'true' includes virtual APN in G-CDR and accounting records. If this object is set to 'false'- Real APN is included in the G-CDRs.")


class _CgprsCgCdrOptionApnSelMode_Type(TruthValue):
    """Custom type cgprsCgCdrOptionApnSelMode based on TruthValue"""
    defaultValue = 2


_CgprsCgCdrOptionApnSelMode_Type.__name__ = "TruthValue"
_CgprsCgCdrOptionApnSelMode_Object = MibScalar
cgprsCgCdrOptionApnSelMode = _CgprsCgCdrOptionApnSelMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 44),
    _CgprsCgCdrOptionApnSelMode_Type()
)
cgprsCgCdrOptionApnSelMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionApnSelMode.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionApnSelMode.setDescription("This object when set to 'true' includes 'APN selection mode' field in G-CDR and sent to CG. The field 'APN selection mode' indicates how the SGSN selected the APN to be used. Selection Mode indicates whether a subscribed APN was selected, or whether a non subscribed APN sent by the MS, or a non-subscribed APN chosen by SGSN was was selected.")


class _CgprsCgCdrOptionDynamicAddr_Type(TruthValue):
    """Custom type cgprsCgCdrOptionDynamicAddr based on TruthValue"""
    defaultValue = 1


_CgprsCgCdrOptionDynamicAddr_Type.__name__ = "TruthValue"
_CgprsCgCdrOptionDynamicAddr_Object = MibScalar
cgprsCgCdrOptionDynamicAddr = _CgprsCgCdrOptionDynamicAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 45),
    _CgprsCgCdrOptionDynamicAddr_Type()
)
cgprsCgCdrOptionDynamicAddr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionDynamicAddr.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionDynamicAddr.setDescription("This object when set to 'true' includes 'Dynamic Address' field in G-CDR and sent to CG. This field indicates that PDP address has been dynamically allocated for that particular PDP context. This field is missing if address is static i.e. part of PDP context subscription.")


class _CgprsCgCdrOptionNip_Type(TruthValue):
    """Custom type cgprsCgCdrOptionNip based on TruthValue"""
    defaultValue = 1


_CgprsCgCdrOptionNip_Type.__name__ = "TruthValue"
_CgprsCgCdrOptionNip_Object = MibScalar
cgprsCgCdrOptionNip = _CgprsCgCdrOptionNip_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 46),
    _CgprsCgCdrOptionNip_Type()
)
cgprsCgCdrOptionNip.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionNip.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionNip.setDescription("This object when set to 'true' includes NIP (Network Initiated PDP context) field in G-CDR and sent to CG. This field indicates that PDP context is network initiated. The field is missing in case of mobile activated PDP context.")


class _CgprsCgCdrOptionPdpAddress_Type(TruthValue):
    """Custom type cgprsCgCdrOptionPdpAddress based on TruthValue"""
    defaultValue = 1


_CgprsCgCdrOptionPdpAddress_Type.__name__ = "TruthValue"
_CgprsCgCdrOptionPdpAddress_Object = MibScalar
cgprsCgCdrOptionPdpAddress = _CgprsCgCdrOptionPdpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 47),
    _CgprsCgCdrOptionPdpAddress_Type()
)
cgprsCgCdrOptionPdpAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionPdpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionPdpAddress.setDescription("This object when set to 'true' includes 'Served PDP Address' field in G-CDR and sent to CG. This field (Served PDP Address) contains the PDP address of the served IMSI. This is a network layer address i.e. of type IP version 4 or IP version 6. This parameter shall be present except when both the PDP type is PPP and dynamic PDP address assignment is used.")


class _CgprsCgCdrOptionPdpType_Type(TruthValue):
    """Custom type cgprsCgCdrOptionPdpType based on TruthValue"""
    defaultValue = 1


_CgprsCgCdrOptionPdpType_Type.__name__ = "TruthValue"
_CgprsCgCdrOptionPdpType_Object = MibScalar
cgprsCgCdrOptionPdpType = _CgprsCgCdrOptionPdpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 48),
    _CgprsCgCdrOptionPdpType_Type()
)
cgprsCgCdrOptionPdpType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionPdpType.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionPdpType.setDescription("This object if set to 'true' includes 'PDP Type' field in G-CDRs. This field defines the PDP type,e.g.IP,PPP or IHOSS:OSP.")


class _CgprsCgCdrOptionSerMsisdn_Type(TruthValue):
    """Custom type cgprsCgCdrOptionSerMsisdn based on TruthValue"""
    defaultValue = 2


_CgprsCgCdrOptionSerMsisdn_Type.__name__ = "TruthValue"
_CgprsCgCdrOptionSerMsisdn_Object = MibScalar
cgprsCgCdrOptionSerMsisdn = _CgprsCgCdrOptionSerMsisdn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 49),
    _CgprsCgCdrOptionSerMsisdn_Type()
)
cgprsCgCdrOptionSerMsisdn.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionSerMsisdn.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionSerMsisdn.setDescription("This object when set to 'true' enable the GGSN to provide the MSISDN number from the create PDP context request in the G-CDRs. This field contains the Mobile Station (MS) ISDN number (MSISDN) of the served party. The term 'served' party is used to describe the mobile subscriber involved in the transaction recorded. If the object is set to 'false', Disable the GGSN to provide MSISDN number in the G-CDRs.")


class _CgprsCgCdrOptionSgsnPlmn_Type(TruthValue):
    """Custom type cgprsCgCdrOptionSgsnPlmn based on TruthValue"""
    defaultValue = 2


_CgprsCgCdrOptionSgsnPlmn_Type.__name__ = "TruthValue"
_CgprsCgCdrOptionSgsnPlmn_Object = MibScalar
cgprsCgCdrOptionSgsnPlmn = _CgprsCgCdrOptionSgsnPlmn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 50),
    _CgprsCgCdrOptionSgsnPlmn_Type()
)
cgprsCgCdrOptionSgsnPlmn.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionSgsnPlmn.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionSgsnPlmn.setDescription("This object whe set to 'true' includes SGSN PLMN ID (MCC and MNC) in the G-CDR and sent to CG. The SGSN PLMN ID field contains a SGSN PLMN Identifier, for the SGSNs which have been connected during the record. This implies that when the MS moves to another PLMN, the G-CDR has to be closed.")


class _CgprsCgCdrOptionCamelCharInfo_Type(TruthValue):
    """Custom type cgprsCgCdrOptionCamelCharInfo based on TruthValue"""
    defaultValue = 2


_CgprsCgCdrOptionCamelCharInfo_Type.__name__ = "TruthValue"
_CgprsCgCdrOptionCamelCharInfo_Object = MibScalar
cgprsCgCdrOptionCamelCharInfo = _CgprsCgCdrOptionCamelCharInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 51),
    _CgprsCgCdrOptionCamelCharInfo_Type()
)
cgprsCgCdrOptionCamelCharInfo.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionCamelCharInfo.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionCamelCharInfo.setReference("3GPP;Technical Specification Group Services and System Aspects;Telecommunication Management;Charging Management; Charging data description for the Packet Switched (PS) domain (Release 5); 3GPP TS 32.215 V5.7.0")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionCamelCharInfo.setDescription("This object if set to 'true', S-CDR CAMEL information recieved from SGSN, which is a copy of Tag and Length from SGSN's CDR (S-CDR) is included in G-CDR. If this object is set to 'false', CAMEL field is not included in G-CDRs.")


class _CgprsCgCdrOptionImeisv_Type(TruthValue):
    """Custom type cgprsCgCdrOptionImeisv based on TruthValue"""
    defaultValue = 2


_CgprsCgCdrOptionImeisv_Type.__name__ = "TruthValue"
_CgprsCgCdrOptionImeisv_Object = MibScalar
cgprsCgCdrOptionImeisv = _CgprsCgCdrOptionImeisv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 52),
    _CgprsCgCdrOptionImeisv_Type()
)
cgprsCgCdrOptionImeisv.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionImeisv.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionImeisv.setDescription("This object when set to 'true' the IMEI (Software Version) IE shall be handled by GGSN in a transparent manner and shall be sent to the Charging gateway that is release 5.0 compliant without any modification. International Mobile Equipment Identity IMEI Software Version (IMEISV): indicates identity of mobile equipment used by the subscriber.")


class _CgprsCgCdrOptionMsTimeZone_Type(TruthValue):
    """Custom type cgprsCgCdrOptionMsTimeZone based on TruthValue"""
    defaultValue = 2


_CgprsCgCdrOptionMsTimeZone_Type.__name__ = "TruthValue"
_CgprsCgCdrOptionMsTimeZone_Object = MibScalar
cgprsCgCdrOptionMsTimeZone = _CgprsCgCdrOptionMsTimeZone_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 53),
    _CgprsCgCdrOptionMsTimeZone_Type()
)
cgprsCgCdrOptionMsTimeZone.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionMsTimeZone.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionMsTimeZone.setDescription("This object when set to 'true' includes MS Time Zone field in the G-CDRs and sent to CG. MS Time Zone indicates the offset between universal time and local time in steps of 15 minutes of where the MS currently resides.")


class _CgprsCgCdrOptionRatType_Type(TruthValue):
    """Custom type cgprsCgCdrOptionRatType based on TruthValue"""
    defaultValue = 2


_CgprsCgCdrOptionRatType_Type.__name__ = "TruthValue"
_CgprsCgCdrOptionRatType_Object = MibScalar
cgprsCgCdrOptionRatType = _CgprsCgCdrOptionRatType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 54),
    _CgprsCgCdrOptionRatType_Type()
)
cgprsCgCdrOptionRatType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionRatType.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionRatType.setDescription("This object when set to 'true' includes Radio Access Type (RAT) IE in the G-CDRs and sent to CG. RAT, indicates whether the SGSN serves the User Equipment (UE) by Universal Terrestrial Radio Access Network (UTRAN) or GSM/EDGE RAN (GERAN).")


class _CgprsCgCdrOptionUserLocInfo_Type(TruthValue):
    """Custom type cgprsCgCdrOptionUserLocInfo based on TruthValue"""
    defaultValue = 2


_CgprsCgCdrOptionUserLocInfo_Type.__name__ = "TruthValue"
_CgprsCgCdrOptionUserLocInfo_Object = MibScalar
cgprsCgCdrOptionUserLocInfo = _CgprsCgCdrOptionUserLocInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 55),
    _CgprsCgCdrOptionUserLocInfo_Type()
)
cgprsCgCdrOptionUserLocInfo.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionUserLocInfo.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCdrOptionUserLocInfo.setDescription("This object when set to 'true' includes the User Location Information IE in G-CDRs and sent to CG. User Location Information gives Cell Global Identity (CGI)/Service Area Identity (SAI) of where the MS is currently located.")


class _CgprsCgServiceRecordIncludeRat_Type(TruthValue):
    """Custom type cgprsCgServiceRecordIncludeRat based on TruthValue"""
    defaultValue = 2


_CgprsCgServiceRecordIncludeRat_Type.__name__ = "TruthValue"
_CgprsCgServiceRecordIncludeRat_Object = MibScalar
cgprsCgServiceRecordIncludeRat = _CgprsCgServiceRecordIncludeRat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 56),
    _CgprsCgServiceRecordIncludeRat_Type()
)
cgprsCgServiceRecordIncludeRat.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgServiceRecordIncludeRat.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgServiceRecordIncludeRat.setDescription("This object when set to 'true', writes the RAT value into into the service record when RAT change is recieved. If this object is set to 'false', it disables the RAT trigger set by the object cgprsCgProfileContentPostRatChange.")


class _CgprsCgServiceRecordIncludePlmn_Type(TruthValue):
    """Custom type cgprsCgServiceRecordIncludePlmn based on TruthValue"""
    defaultValue = 2


_CgprsCgServiceRecordIncludePlmn_Type.__name__ = "TruthValue"
_CgprsCgServiceRecordIncludePlmn_Object = MibScalar
cgprsCgServiceRecordIncludePlmn = _CgprsCgServiceRecordIncludePlmn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 57),
    _CgprsCgServiceRecordIncludePlmn_Type()
)
cgprsCgServiceRecordIncludePlmn.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgServiceRecordIncludePlmn.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgServiceRecordIncludePlmn.setDescription("This object when set to 'true', writes the PLMN-ID of the PDP into the service record when there is change in the PLMN-ID. If this object is set to 'false', it disables the plmn trigger set by the object cgprsCgProfileContentPostPlmnChange.")


class _CgprsCgChargingSrcInterface_Type(Integer32):
    """Custom type cgprsCgChargingSrcInterface based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_CgprsCgChargingSrcInterface_Type.__name__ = "Integer32"
_CgprsCgChargingSrcInterface_Object = MibScalar
cgprsCgChargingSrcInterface = _CgprsCgChargingSrcInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 58),
    _CgprsCgChargingSrcInterface_Type()
)
cgprsCgChargingSrcInterface.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgChargingSrcInterface.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgChargingSrcInterface.setDescription("This object specifies the loopback interface to be used by GGSN as the charging source interface. When this is set to any value other than -1, the GTP path to the charging gateways will be re-created with the new address obtained from the loopback interface and this address will be used for all the charging messages in GGSN. When this is set to -1, the global GTP virtual template will be used as source interface for all charging messages.")


class _CgprsCgServiceRecordIncludeUserLocInfo_Type(TruthValue):
    """Custom type cgprsCgServiceRecordIncludeUserLocInfo based on TruthValue"""
    defaultValue = 2


_CgprsCgServiceRecordIncludeUserLocInfo_Type.__name__ = "TruthValue"
_CgprsCgServiceRecordIncludeUserLocInfo_Object = MibScalar
cgprsCgServiceRecordIncludeUserLocInfo = _CgprsCgServiceRecordIncludeUserLocInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 59),
    _CgprsCgServiceRecordIncludeUserLocInfo_Type()
)
cgprsCgServiceRecordIncludeUserLocInfo.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgServiceRecordIncludeUserLocInfo.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgServiceRecordIncludeUserLocInfo.setDescription("When this object is set to 'true', the user location information of the PDP is written into the service record when there is change in the user location information. When this object is set to 'false', the user location information of the PDP is not written into the service record.")
_CgprsCgGroupTable_Object = MibTable
cgprsCgGroupTable = _CgprsCgGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 60)
)
if mibBuilder.loadTexts:
    cgprsCgGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGroupTable.setDescription("Charging gateway group table. The table contains a list of charging groups. In each charging group, a unique primary, secondary, and tertiary charging gateway, and iSCSI target can be defined and associated with an APN. Charging group enables sending charging records belonging to different APNs to different destinations.")
_CgprsCgGroupEntry_Object = MibTableRow
cgprsCgGroupEntry = _CgprsCgGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 60, 1)
)
cgprsCgGroupEntry.setIndexNames(
    (0, "CISCO-GPRS-CHARGING-MIB", "cgprsCgGroupIndex"),
)
if mibBuilder.loadTexts:
    cgprsCgGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGroupEntry.setDescription("A conceptual row in the cgprsCgGroupTable. A row is created in cgprsCgGroupTable whenever a charing group is configured, whereas a row is deleted on removal/unconfiguration of a charging group.")


class _CgprsCgGroupIndex_Type(Integer32):
    """Custom type cgprsCgGroupIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 29),
    )


_CgprsCgGroupIndex_Type.__name__ = "Integer32"
_CgprsCgGroupIndex_Object = MibTableColumn
cgprsCgGroupIndex = _CgprsCgGroupIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 60, 1, 1),
    _CgprsCgGroupIndex_Type()
)
cgprsCgGroupIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgprsCgGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGroupIndex.setDescription("A locally unique identifier for the charging groups on GGSN. Note: There is support for only 30 charging groups (0-29). Where charging group 0 is also referred as default charging gateway group.")


class _CgprsCgGroupIscsi_Type(SnmpAdminString):
    """Custom type cgprsCgGroupIscsi based on SnmpAdminString"""
    defaultValue = OctetString("")


_CgprsCgGroupIscsi_Type.__name__ = "SnmpAdminString"
_CgprsCgGroupIscsi_Object = MibTableColumn
cgprsCgGroupIscsi = _CgprsCgGroupIscsi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 60, 1, 2),
    _CgprsCgGroupIscsi_Type()
)
cgprsCgGroupIscsi.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgGroupIscsi.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGroupIscsi.setDescription("This object specifies the iSCSI gateway name for the charging group.")


class _CgprsCgGroupServiceMode_Type(Integer32):
    """Custom type cgprsCgGroupServiceMode based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("operational", 1),
          ("maintenance", 2))
    )


_CgprsCgGroupServiceMode_Type.__name__ = "Integer32"
_CgprsCgGroupServiceMode_Object = MibTableColumn
cgprsCgGroupServiceMode = _CgprsCgGroupServiceMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 60, 1, 3),
    _CgprsCgGroupServiceMode_Type()
)
cgprsCgGroupServiceMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgGroupServiceMode.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGroupServiceMode.setDescription("This object specifies the charging service-mode for a charging group. The charging functions in the GGSN involve mainly collection/accumulation of CDRs and transmitting CDRs to the Charging Gateways. The charging service-mode function has no impact to the collection/accumulation of CDRs. The charging service mode function only involves the transmission of CDRs to the charging gateways. The charging service-mode has the following two states: 'operational' : In this state, the charging group will observe normal charging operations. That is, accumulation and transmission of CDRs to the charging gateway will continue as is done normally. 'maintenance' : In this state, transmission of CDRs to the charging gateways will not be performed; However, collection and accumulation of CDRs will continue as is done normally. When the GGSN is in 'maintenance' mode, all the charging configurations will be allowed. In the system-init phase, the charging service mode CLI configs will not be handled. The handling of 'Redirecting Request', 'Node Alive' and charging gateway switchover mechanisms will not be performed while the charging is in maintenance mode. After the mode is changed to operational mode, the messages in the pending queue will be sent towards the newly configured active charging gateway and the normal functions will continue from thereon. When switching between modes, traps will be generated using cgprsCgGatewayGroupInServiceModeNotif and cgprsCgGatewayGroupMaintenanceModeNotif.")


class _CgprsCgGroupSwitchOverPriority_Type(TruthValue):
    """Custom type cgprsCgGroupSwitchOverPriority based on TruthValue"""
    defaultValue = 2


_CgprsCgGroupSwitchOverPriority_Type.__name__ = "TruthValue"
_CgprsCgGroupSwitchOverPriority_Object = MibTableColumn
cgprsCgGroupSwitchOverPriority = _CgprsCgGroupSwitchOverPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 60, 1, 4),
    _CgprsCgGroupSwitchOverPriority_Type()
)
cgprsCgGroupSwitchOverPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgGroupSwitchOverPriority.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGroupSwitchOverPriority.setDescription("This object specifies the switch over priority mechanism. 'true' - If a higher priority CG comes up, it becomes the active CG. 'false' - If a higher priority CG comes up, the existing active CG continues to be active.")
_CgprsCgGroupRowStatus_Type = RowStatus
_CgprsCgGroupRowStatus_Object = MibTableColumn
cgprsCgGroupRowStatus = _CgprsCgGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 60, 1, 5),
    _CgprsCgGroupRowStatus_Type()
)
cgprsCgGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGroupRowStatus.setDescription("This object is used to create a new row or delete an existing row in this table.")
_CgprsCgGatewayIpTable_Object = MibTable
cgprsCgGatewayIpTable = _CgprsCgGatewayIpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 61)
)
if mibBuilder.loadTexts:
    cgprsCgGatewayIpTable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayIpTable.setDescription("Charging gateway table. The table contains a list of charging gateways. A charging gateway contains databases to store the collected G-CDRs for billing purposes.")
_CgprsCgGatewayIpEntry_Object = MibTableRow
cgprsCgGatewayIpEntry = _CgprsCgGatewayIpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 61, 1)
)
cgprsCgGatewayIpEntry.setIndexNames(
    (0, "CISCO-GPRS-CHARGING-MIB", "cgprsCgGroupIndex"),
    (0, "CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayIpIndex"),
)
if mibBuilder.loadTexts:
    cgprsCgGatewayIpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayIpEntry.setDescription("A conceptual row in the cgprsCgGatewayIpTable.")


class _CgprsCgGatewayIpIndex_Type(Unsigned32):
    """Custom type cgprsCgGatewayIpIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CgprsCgGatewayIpIndex_Type.__name__ = "Unsigned32"
_CgprsCgGatewayIpIndex_Object = MibTableColumn
cgprsCgGatewayIpIndex = _CgprsCgGatewayIpIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 61, 1, 1),
    _CgprsCgGatewayIpIndex_Type()
)
cgprsCgGatewayIpIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgprsCgGatewayIpIndex.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayIpIndex.setDescription("An unique identifier for the CG.")
_CgprsCgGatewayIpAddrType_Type = InetAddressType
_CgprsCgGatewayIpAddrType_Object = MibTableColumn
cgprsCgGatewayIpAddrType = _CgprsCgGatewayIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 61, 1, 2),
    _CgprsCgGatewayIpAddrType_Type()
)
cgprsCgGatewayIpAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgGatewayIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayIpAddrType.setDescription("This object specifies the type of Internet address given in cgprsCgGatewayIpAddr.")
_CgprsCgGatewayIpAddr_Type = InetAddress
_CgprsCgGatewayIpAddr_Object = MibTableColumn
cgprsCgGatewayIpAddr = _CgprsCgGatewayIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 61, 1, 3),
    _CgprsCgGatewayIpAddr_Type()
)
cgprsCgGatewayIpAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgGatewayIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayIpAddr.setDescription("This object specifies the IP address that is used to uniquely identify the CG.")


class _CgprsCgGatewayOperStatus_Type(Integer32):
    """Custom type cgprsCgGatewayOperStatus based on Integer32"""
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
        *(("undefined", 1),
          ("active", 2),
          ("standby", 3))
    )


_CgprsCgGatewayOperStatus_Type.__name__ = "Integer32"
_CgprsCgGatewayOperStatus_Object = MibTableColumn
cgprsCgGatewayOperStatus = _CgprsCgGatewayOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 61, 1, 4),
    _CgprsCgGatewayOperStatus_Type()
)
cgprsCgGatewayOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayOperStatus.setDescription("This object is used to indicate what is the operation status of the configured charging gateway. undefined(1) The operation status of the CG is neither active nor standby. active(2) The operation status of the CG is active standby(3) The operation status of the CG is standby")


class _CgprsCgGatewayLinkState_Type(Integer32):
    """Custom type cgprsCgGatewayLinkState based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("on", 1),
          ("off", 2),
          ("pending", 3))
    )


_CgprsCgGatewayLinkState_Type.__name__ = "Integer32"
_CgprsCgGatewayLinkState_Object = MibTableColumn
cgprsCgGatewayLinkState = _CgprsCgGatewayLinkState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 61, 1, 5),
    _CgprsCgGatewayLinkState_Type()
)
cgprsCgGatewayLinkState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayLinkState.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayLinkState.setDescription("This object is used to indicate the reachability of the CG. on(1) The CG is reachable off(2) The CG is not reachable pending(3) The CG is not reachable but the GGSN is trying to establish a connection")
_CgprsCgGateway_Type = CgprsCgGatewayType
_CgprsCgGateway_Object = MibTableColumn
cgprsCgGateway = _CgprsCgGateway_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 61, 1, 6),
    _CgprsCgGateway_Type()
)
cgprsCgGateway.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGateway.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGateway.setDescription("This object indicates the type of GPRS charging gateway.")
_CgprsCgGatewayIpRowStatus_Type = RowStatus
_CgprsCgGatewayIpRowStatus_Object = MibTableColumn
cgprsCgGatewayIpRowStatus = _CgprsCgGatewayIpRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 61, 1, 7),
    _CgprsCgGatewayIpRowStatus_Type()
)
cgprsCgGatewayIpRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgGatewayIpRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayIpRowStatus.setDescription("This object is used to create a new row or delete an existing row in this table.")
_CgprsCgProfileContentDccaProfileTable_Object = MibTable
cgprsCgProfileContentDccaProfileTable = _CgprsCgProfileContentDccaProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 62)
)
if mibBuilder.loadTexts:
    cgprsCgProfileContentDccaProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileContentDccaProfileTable.setDescription("This table contains the list of DCCA Profiles configured as part of the charging profile.")
_CgprsCgProfileContentDccaProfileEntry_Object = MibTableRow
cgprsCgProfileContentDccaProfileEntry = _CgprsCgProfileContentDccaProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 62, 1)
)
cgprsCgProfileContentDccaProfileEntry.setIndexNames(
    (0, "CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileNum"),
    (0, "CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentDccaProfileName"),
)
if mibBuilder.loadTexts:
    cgprsCgProfileContentDccaProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileContentDccaProfileEntry.setDescription("An Entry contains the DCCA profile name.")


class _CgprsCgProfileContentDccaProfileName_Type(SnmpAdminString):
    """Custom type cgprsCgProfileContentDccaProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 40),
    )


_CgprsCgProfileContentDccaProfileName_Type.__name__ = "SnmpAdminString"
_CgprsCgProfileContentDccaProfileName_Object = MibTableColumn
cgprsCgProfileContentDccaProfileName = _CgprsCgProfileContentDccaProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 62, 1, 1),
    _CgprsCgProfileContentDccaProfileName_Type()
)
cgprsCgProfileContentDccaProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgprsCgProfileContentDccaProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileContentDccaProfileName.setReference("cGgsnSADccaProfileName is defined in CISCO-GGSN-SERVICE-AWARE-MIB.")
if mibBuilder.loadTexts:
    cgprsCgProfileContentDccaProfileName.setDescription("This object specifies a DCCA client to use to communicate with a DCCA server in a GGSN charging profile. The value must be same as an entry in cGgsnSADccaProfileTable identified by cGgsnSADccaProfileName.")
_CgprsCgProfileContentDccaProfileRowStatus_Type = RowStatus
_CgprsCgProfileContentDccaProfileRowStatus_Object = MibTableColumn
cgprsCgProfileContentDccaProfileRowStatus = _CgprsCgProfileContentDccaProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 62, 1, 2),
    _CgprsCgProfileContentDccaProfileRowStatus_Type()
)
cgprsCgProfileContentDccaProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileContentDccaProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileContentDccaProfileRowStatus.setDescription("This object is used to create a new row or delete an existing row in this table. This object must be set to 'creatAndGo' to create an entry and set to 'destroy' to delete an entry. The value in any column may be modified any time even the value of this entry rowStatus object is 'active'.")


class _CgprsCgProfileContentDccaProfileWeight_Type(Unsigned32):
    """Custom type cgprsCgProfileContentDccaProfileWeight based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CgprsCgProfileContentDccaProfileWeight_Type.__name__ = "Unsigned32"
_CgprsCgProfileContentDccaProfileWeight_Object = MibTableColumn
cgprsCgProfileContentDccaProfileWeight = _CgprsCgProfileContentDccaProfileWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 62, 1, 3),
    _CgprsCgProfileContentDccaProfileWeight_Type()
)
cgprsCgProfileContentDccaProfileWeight.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsCgProfileContentDccaProfileWeight.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgProfileContentDccaProfileWeight.setDescription("This object specifies the DCCA profile Round Robin weight")


class _CgprsCgScdrEnable_Type(TruthValue):
    """Custom type cgprsCgScdrEnable based on TruthValue"""
    defaultValue = 2


_CgprsCgScdrEnable_Type.__name__ = "TruthValue"
_CgprsCgScdrEnable_Object = MibScalar
cgprsCgScdrEnable = _CgprsCgScdrEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 1, 63),
    _CgprsCgScdrEnable_Type()
)
cgprsCgScdrEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgScdrEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgScdrEnable.setDescription("This object specifies whether the SGW CDR generation is enabled or disabled, for the sessions in SPGW mode. When set to 'true' SGW mode CDR generation is enabled. when set to 'false' SGW mode CDR generation is Disabled. By default the value of this object is 'false'.")
_CiscoGprsChargingOthers_ObjectIdentity = ObjectIdentity
ciscoGprsChargingOthers = _CiscoGprsChargingOthers_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 2)
)
_CiscoGprsChargingStats_ObjectIdentity = ObjectIdentity
ciscoGprsChargingStats = _CiscoGprsChargingStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3)
)
_CgprsCgDownTimes_Type = Counter32
_CgprsCgDownTimes_Object = MibScalar
cgprsCgDownTimes = _CgprsCgDownTimes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 1),
    _CgprsCgDownTimes_Type()
)
cgprsCgDownTimes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgDownTimes.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgDownTimes.setUnits("transitions")
if mibBuilder.loadTexts:
    cgprsCgDownTimes.setDescription("The number of occurrences of cgprsCgAlarmEchoFailure traps state transitions since system startup. Trigger Condition: This counter is incremented when the GGSN detects a CG has gone down. Condition includes, a) Link state down. b) Redirection request.")
_CgprsCgAccPtNum_Type = Counter32
_CgprsCgAccPtNum_Object = MibScalar
cgprsCgAccPtNum = _CgprsCgAccPtNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 2),
    _CgprsCgAccPtNum_Type()
)
cgprsCgAccPtNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgAccPtNum.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgAccPtNum.setUnits("access-points")
if mibBuilder.loadTexts:
    cgprsCgAccPtNum.setDescription("The number of access points for which charging data is being collected. Trigger Condition: This counter is triggered when a CDR is opened for a PDP and that PDP belongs to a new APN.")
_CgprsCgCdrOpenedNum_Type = Gauge32
_CgprsCgCdrOpenedNum_Object = MibScalar
cgprsCgCdrOpenedNum = _CgprsCgCdrOpenedNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 3),
    _CgprsCgCdrOpenedNum_Type()
)
cgprsCgCdrOpenedNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgCdrOpenedNum.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCdrOpenedNum.setUnits("CDRs")
if mibBuilder.loadTexts:
    cgprsCgCdrOpenedNum.setDescription("The number of currently opened G-CDRs on the GGSN. A G-CDR shall be opened for each activated PDP context. Trigger Condition: This counter is triggered when a new CDR is opened. This new CDR might be opened initially and also due to the closure of the existing opened CDR.")
_CgprsCgCdrClosedNum_Type = Gauge32
_CgprsCgCdrClosedNum_Object = MibScalar
cgprsCgCdrClosedNum = _CgprsCgCdrClosedNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 4),
    _CgprsCgCdrClosedNum_Type()
)
cgprsCgCdrClosedNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgCdrClosedNum.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgCdrClosedNum.setUnits("CDRs")
if mibBuilder.loadTexts:
    cgprsCgCdrClosedNum.setDescription("The number of currently closed G-CDRs on the GGSN which have not been sent to the CG. The G-CDR shall be closed on encountering some trigger conditions. In the event that the G-CDR is closed and the PDP remains active, a new G-CDR will be opened for the PDP. Trigger Condition: This counter is triggered when the CDR is closed. The closure might be due to different trigger conditions. a) Clearing of the CDR using CLI. b) Tigger conditions like vloume limit, time limit, sgsn change limit, container change limit set with configuration objects. c) CDR size reaches maximum.")
_CgprsCgContainerNum_Type = Gauge32
_CgprsCgContainerNum_Object = MibScalar
cgprsCgContainerNum = _CgprsCgContainerNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 5),
    _CgprsCgContainerNum_Type()
)
cgprsCgContainerNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgContainerNum.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgContainerNum.setUnits("containers")
if mibBuilder.loadTexts:
    cgprsCgContainerNum.setDescription("The number of currently open or closed charging containers. Trigger Condition: This counter is triggered when the CDR is closed or the CDR is updated.")
_CgprsCgPendingMsgNum_Type = Gauge32
_CgprsCgPendingMsgNum_Object = MibScalar
cgprsCgPendingMsgNum = _CgprsCgPendingMsgNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 6),
    _CgprsCgPendingMsgNum_Type()
)
cgprsCgPendingMsgNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgPendingMsgNum.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgPendingMsgNum.setUnits("messages")
if mibBuilder.loadTexts:
    cgprsCgPendingMsgNum.setDescription("The number of currently pending G-CDR output messages. Trigger Condition: This counter is triggered when the CDR is sent to the CG and the response from the CG failed.")
_CgprsCgSentMsgNum_Type = Counter32
_CgprsCgSentMsgNum_Object = MibScalar
cgprsCgSentMsgNum = _CgprsCgSentMsgNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 7),
    _CgprsCgSentMsgNum_Type()
)
cgprsCgSentMsgNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgSentMsgNum.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgSentMsgNum.setUnits("messages")
if mibBuilder.loadTexts:
    cgprsCgSentMsgNum.setDescription("The number of transmitted G-CDR output messages since the charging service is enabled. The sent G-CDR is the CDR that was sent to the CG for which the GGSN got a response back from the CG. Trigger Condition: This counter is incremented when a CDR is sent to the CG and got a positive response.")
_CgprsCgTotalCdrOpened_Type = Counter32
_CgprsCgTotalCdrOpened_Object = MibScalar
cgprsCgTotalCdrOpened = _CgprsCgTotalCdrOpened_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 8),
    _CgprsCgTotalCdrOpened_Type()
)
cgprsCgTotalCdrOpened.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgTotalCdrOpened.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgTotalCdrOpened.setUnits("CDRs")
if mibBuilder.loadTexts:
    cgprsCgTotalCdrOpened.setDescription("This object gives the total number of CDRs opened on the GGSN, either since system startup or since the last time the charging statistics was cleared. Trigger Condition: This counter is incremented when a new CDR is opened. This new CDR might be opened initially and also due to the closure of the existing opened CDR.")
_CgprsCgTotalContainerCreated_Type = Counter32
_CgprsCgTotalContainerCreated_Object = MibScalar
cgprsCgTotalContainerCreated = _CgprsCgTotalContainerCreated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 9),
    _CgprsCgTotalContainerCreated_Type()
)
cgprsCgTotalContainerCreated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgTotalContainerCreated.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgTotalContainerCreated.setUnits("containers")
if mibBuilder.loadTexts:
    cgprsCgTotalContainerCreated.setDescription("This object gives the total number of containers created on the GGSN, either since system startup or since the last time the charging statistics was cleared. Trigger Condition: This counter is incremented when the CDR is closed or the CDR is updated.")
_CgprsCgTotalServiceRecords_Type = Counter32
_CgprsCgTotalServiceRecords_Object = MibScalar
cgprsCgTotalServiceRecords = _CgprsCgTotalServiceRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 10),
    _CgprsCgTotalServiceRecords_Type()
)
cgprsCgTotalServiceRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgTotalServiceRecords.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgTotalServiceRecords.setUnits("records")
if mibBuilder.loadTexts:
    cgprsCgTotalServiceRecords.setDescription("This object reflects the total number of service records created on the GGSN, either since the system startup or since the time the service aware feature is enabled. Trigger Condition: This counter is incremented when the service record is closed.")
_CgprsCgGatewayGroupStatisticsTable_Object = MibTable
cgprsCgGatewayGroupStatisticsTable = _CgprsCgGatewayGroupStatisticsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 11)
)
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupStatisticsTable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupStatisticsTable.setDescription("This table contains the charging statistics of all the charging groups on this GGSN.")
_CgprsCgGatewayGroupStatisticsEntry_Object = MibTableRow
cgprsCgGatewayGroupStatisticsEntry = _CgprsCgGatewayGroupStatisticsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 11, 1)
)
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupStatisticsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupStatisticsEntry.setDescription("This object indicates the entry for each charging group in statistics table. An entry will be created in the statistics table whenever a charging group is configured, whereas an entry will be removed from the table on unconfiguration of the charging group.")
_CgprsCgGatewayGroupCgDownTimes_Type = Counter32
_CgprsCgGatewayGroupCgDownTimes_Object = MibTableColumn
cgprsCgGatewayGroupCgDownTimes = _CgprsCgGatewayGroupCgDownTimes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 11, 1, 1),
    _CgprsCgGatewayGroupCgDownTimes_Type()
)
cgprsCgGatewayGroupCgDownTimes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupCgDownTimes.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupCgDownTimes.setUnits("transitions")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupCgDownTimes.setDescription("This object indicates the number of occurrences of cgprsCgAlarmEchoFailure traps state transitions since system startup. Trigger Condition: This counter is incremented when the GGSN detects a CG has gone down. Condition includes, a) Link state down. b) Redirection request.")
_CgprsCgGatewayGroupAccPtNum_Type = Counter32
_CgprsCgGatewayGroupAccPtNum_Object = MibTableColumn
cgprsCgGatewayGroupAccPtNum = _CgprsCgGatewayGroupAccPtNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 11, 1, 2),
    _CgprsCgGatewayGroupAccPtNum_Type()
)
cgprsCgGatewayGroupAccPtNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAccPtNum.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAccPtNum.setUnits("access-points")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAccPtNum.setDescription("This object indicates the number of access points configured with a charging group for which charging data is being collected. Trigger Condition: This counter is triggered when a CDR is opened for a PDP and that PDP belongs to a new APN.")


class _CgprsCgGatewayGroupCdrOpenedNum_Type(Unsigned32):
    """Custom type cgprsCgGatewayGroupCdrOpenedNum based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CgprsCgGatewayGroupCdrOpenedNum_Type.__name__ = "Unsigned32"
_CgprsCgGatewayGroupCdrOpenedNum_Object = MibTableColumn
cgprsCgGatewayGroupCdrOpenedNum = _CgprsCgGatewayGroupCdrOpenedNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 11, 1, 3),
    _CgprsCgGatewayGroupCdrOpenedNum_Type()
)
cgprsCgGatewayGroupCdrOpenedNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupCdrOpenedNum.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupCdrOpenedNum.setUnits("CDRs")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupCdrOpenedNum.setDescription("This object indicates the number of currently opened G-CDRs on GGSN for a charging group. A G-CDR shall be opened for each activated PDP context. Trigger Condition: This counter is triggered when a new CDR is opened. This new CDR might be opened initially and also due to the closure of the existing opened CDR.")


class _CgprsCgGatewayGroupCdrClosedNum_Type(Unsigned32):
    """Custom type cgprsCgGatewayGroupCdrClosedNum based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CgprsCgGatewayGroupCdrClosedNum_Type.__name__ = "Unsigned32"
_CgprsCgGatewayGroupCdrClosedNum_Object = MibTableColumn
cgprsCgGatewayGroupCdrClosedNum = _CgprsCgGatewayGroupCdrClosedNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 11, 1, 4),
    _CgprsCgGatewayGroupCdrClosedNum_Type()
)
cgprsCgGatewayGroupCdrClosedNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupCdrClosedNum.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupCdrClosedNum.setUnits("CDRs")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupCdrClosedNum.setDescription("This object indicates the number of currently closed G-CDRs on GGSN for a charging group, which have not been sent to the CG. The G-CDR shall be closed on encountering some trigger conditions. In the event that the G-CDR is closed and the PDP remains active, a new G-CDR will be opened for the PDP. Trigger Condition: This counter is triggered when the CDR is closed. The closure might be due to different trigger conditions. a) Clearing of the CDR using CLI. b) Tigger conditions like vloume limit, time limit, sgsn change limit, container change limit set with configuration objects. c) CDR size reaches maximum.")


class _CgprsCgGatewayGroupContainerNum_Type(Unsigned32):
    """Custom type cgprsCgGatewayGroupContainerNum based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CgprsCgGatewayGroupContainerNum_Type.__name__ = "Unsigned32"
_CgprsCgGatewayGroupContainerNum_Object = MibTableColumn
cgprsCgGatewayGroupContainerNum = _CgprsCgGatewayGroupContainerNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 11, 1, 5),
    _CgprsCgGatewayGroupContainerNum_Type()
)
cgprsCgGatewayGroupContainerNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupContainerNum.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupContainerNum.setUnits("containers")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupContainerNum.setDescription("This object indicates the number of currently open or closed charging containers for a charging group. Trigger Condition: This counter is triggered when the CDR is closed or the CDR is updated.")


class _CgprsCgGatewayGroupServiceRecordsNum_Type(Unsigned32):
    """Custom type cgprsCgGatewayGroupServiceRecordsNum based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CgprsCgGatewayGroupServiceRecordsNum_Type.__name__ = "Unsigned32"
_CgprsCgGatewayGroupServiceRecordsNum_Object = MibTableColumn
cgprsCgGatewayGroupServiceRecordsNum = _CgprsCgGatewayGroupServiceRecordsNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 11, 1, 6),
    _CgprsCgGatewayGroupServiceRecordsNum_Type()
)
cgprsCgGatewayGroupServiceRecordsNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupServiceRecordsNum.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupServiceRecordsNum.setUnits("records")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupServiceRecordsNum.setDescription("This object indcates the number of currently created service records on GGSN for a charging group. Trigger Condition: This counter is triggered when the service record is closed.")


class _CgprsCgGatewayGroupPendingMsgNum_Type(Unsigned32):
    """Custom type cgprsCgGatewayGroupPendingMsgNum based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CgprsCgGatewayGroupPendingMsgNum_Type.__name__ = "Unsigned32"
_CgprsCgGatewayGroupPendingMsgNum_Object = MibTableColumn
cgprsCgGatewayGroupPendingMsgNum = _CgprsCgGatewayGroupPendingMsgNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 11, 1, 7),
    _CgprsCgGatewayGroupPendingMsgNum_Type()
)
cgprsCgGatewayGroupPendingMsgNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupPendingMsgNum.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupPendingMsgNum.setUnits("messages")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupPendingMsgNum.setDescription("This object indicates the number of currently pending G-CDR output messages for a charging group. Trigger Condition: This counter is triggered when the CDR is sent to the CG or iSCSI and the response from the CG or iSCSI target failed.")


class _CgprsCgGatewayGroupCdrPendingMsgIscsiNum_Type(Unsigned32):
    """Custom type cgprsCgGatewayGroupCdrPendingMsgIscsiNum based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CgprsCgGatewayGroupCdrPendingMsgIscsiNum_Type.__name__ = "Unsigned32"
_CgprsCgGatewayGroupCdrPendingMsgIscsiNum_Object = MibTableColumn
cgprsCgGatewayGroupCdrPendingMsgIscsiNum = _CgprsCgGatewayGroupCdrPendingMsgIscsiNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 11, 1, 8),
    _CgprsCgGatewayGroupCdrPendingMsgIscsiNum_Type()
)
cgprsCgGatewayGroupCdrPendingMsgIscsiNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupCdrPendingMsgIscsiNum.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupCdrPendingMsgIscsiNum.setUnits("messages")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupCdrPendingMsgIscsiNum.setDescription("This object indicates the number of currently pending G-CDR output messages for a charging group in the iSCSI path. Trigger Condition: This counter is triggered when the CDR is sent to the iSCSI and response from the iSCSI target failed.")


class _CgprsCgGatewayGroupCdrPendingMsgCgPathNum_Type(Unsigned32):
    """Custom type cgprsCgGatewayGroupCdrPendingMsgCgPathNum based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CgprsCgGatewayGroupCdrPendingMsgCgPathNum_Type.__name__ = "Unsigned32"
_CgprsCgGatewayGroupCdrPendingMsgCgPathNum_Object = MibTableColumn
cgprsCgGatewayGroupCdrPendingMsgCgPathNum = _CgprsCgGatewayGroupCdrPendingMsgCgPathNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 11, 1, 9),
    _CgprsCgGatewayGroupCdrPendingMsgCgPathNum_Type()
)
cgprsCgGatewayGroupCdrPendingMsgCgPathNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupCdrPendingMsgCgPathNum.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupCdrPendingMsgCgPathNum.setUnits("messages")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupCdrPendingMsgCgPathNum.setDescription("The number of currently pending G-CDR output messages for a charging group in the CG path. Trigger Condition: This counter is triggered when the CDR is sent to the CG and response from the CG target failed.")


class _CgprsCgGatewayGroupCdrPendingMsgMaintNum_Type(Unsigned32):
    """Custom type cgprsCgGatewayGroupCdrPendingMsgMaintNum based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CgprsCgGatewayGroupCdrPendingMsgMaintNum_Type.__name__ = "Unsigned32"
_CgprsCgGatewayGroupCdrPendingMsgMaintNum_Object = MibTableColumn
cgprsCgGatewayGroupCdrPendingMsgMaintNum = _CgprsCgGatewayGroupCdrPendingMsgMaintNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 11, 1, 10),
    _CgprsCgGatewayGroupCdrPendingMsgMaintNum_Type()
)
cgprsCgGatewayGroupCdrPendingMsgMaintNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupCdrPendingMsgMaintNum.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupCdrPendingMsgMaintNum.setUnits("messages")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupCdrPendingMsgMaintNum.setDescription("This object indicates the number of currently pending G-CDR output messages for a charging group, when the charging group service mode is maintenance. Trigger Condition: This counter is triggered when there are pending G-CDR output messages and the charging group is moved to maintenance mode.")
_CgprsCgGatewayGroupTotalCdrOpened_Type = Counter32
_CgprsCgGatewayGroupTotalCdrOpened_Object = MibTableColumn
cgprsCgGatewayGroupTotalCdrOpened = _CgprsCgGatewayGroupTotalCdrOpened_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 11, 1, 11),
    _CgprsCgGatewayGroupTotalCdrOpened_Type()
)
cgprsCgGatewayGroupTotalCdrOpened.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupTotalCdrOpened.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupTotalCdrOpened.setUnits("CDRs")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupTotalCdrOpened.setDescription("This object indicates the total number of CDRs opened on the GGSN for a charging group, either since system startup or since the last time the charging statistics was cleared. Trigger Condition: This counter is incremented when a new CDR is opened. This new CDR might be opened initially and also due to the closure of the existing opened CDR.")
_CgprsCgGatewayGroupTotalContainerCreated_Type = Counter32
_CgprsCgGatewayGroupTotalContainerCreated_Object = MibTableColumn
cgprsCgGatewayGroupTotalContainerCreated = _CgprsCgGatewayGroupTotalContainerCreated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 11, 1, 12),
    _CgprsCgGatewayGroupTotalContainerCreated_Type()
)
cgprsCgGatewayGroupTotalContainerCreated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupTotalContainerCreated.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupTotalContainerCreated.setUnits("containers")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupTotalContainerCreated.setDescription("This object indicates the total number of containers created on the GGSN for a charging group, either since system startup or since the last time the charging statistics was cleared. Trigger Condition: This counter is incremented when the CDR is closed or the CDR is updated.")
_CgprsCgGatewayGroupTotalServiceRecords_Type = Counter32
_CgprsCgGatewayGroupTotalServiceRecords_Object = MibTableColumn
cgprsCgGatewayGroupTotalServiceRecords = _CgprsCgGatewayGroupTotalServiceRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 11, 1, 13),
    _CgprsCgGatewayGroupTotalServiceRecords_Type()
)
cgprsCgGatewayGroupTotalServiceRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupTotalServiceRecords.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupTotalServiceRecords.setUnits("records")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupTotalServiceRecords.setDescription("This object indicates the total number of service records created on GGSN for a charging group, either since the system startup or since the time the service aware feature is enabled. Trigger Condition: This counter is incremented when the service record is closed.")
_CgprsCgGatewayGroupTotalSentMsg_Type = Counter32
_CgprsCgGatewayGroupTotalSentMsg_Object = MibTableColumn
cgprsCgGatewayGroupTotalSentMsg = _CgprsCgGatewayGroupTotalSentMsg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 11, 1, 14),
    _CgprsCgGatewayGroupTotalSentMsg_Type()
)
cgprsCgGatewayGroupTotalSentMsg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupTotalSentMsg.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupTotalSentMsg.setUnits("messages")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupTotalSentMsg.setDescription("This object indicates the total number of G-CDR output messages sent from a charging group on the GGSN since the charging service is enabled. Trigger Condition: This counter is incremented when a CDR is sent either to a CG or an iSCSI target and got a positive response.")
_CgprsCgGatewayGroupTotalSentMsgToIscsi_Type = Counter32
_CgprsCgGatewayGroupTotalSentMsgToIscsi_Object = MibTableColumn
cgprsCgGatewayGroupTotalSentMsgToIscsi = _CgprsCgGatewayGroupTotalSentMsgToIscsi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 11, 1, 15),
    _CgprsCgGatewayGroupTotalSentMsgToIscsi_Type()
)
cgprsCgGatewayGroupTotalSentMsgToIscsi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupTotalSentMsgToIscsi.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupTotalSentMsgToIscsi.setUnits("messages")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupTotalSentMsgToIscsi.setDescription("This object indicates the total number of G-CDR output messages sent from a charging group on the GGSN to an iSCSI target since the charging service is enabled. Trigger Condition: This counter is incremented when a CDR is sent to the iSCSI target and got a positive response.")
_CgprsCgGatewayGroupTotalSentMsgToCg_Type = Counter32
_CgprsCgGatewayGroupTotalSentMsgToCg_Object = MibTableColumn
cgprsCgGatewayGroupTotalSentMsgToCg = _CgprsCgGatewayGroupTotalSentMsgToCg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 3, 11, 1, 16),
    _CgprsCgGatewayGroupTotalSentMsgToCg_Type()
)
cgprsCgGatewayGroupTotalSentMsgToCg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupTotalSentMsgToCg.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupTotalSentMsgToCg.setUnits("messages")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupTotalSentMsgToCg.setDescription("This object indicates the total number of G-CDR output messages sent from a charging group on the GGSN to a CG since the charging service is enabled. Trigger Condition: This counter is incremented when a CDR is sent to a CG and got a positive response.")
_CiscoGprsChargingAlarms_ObjectIdentity = ObjectIdentity
ciscoGprsChargingAlarms = _CiscoGprsChargingAlarms_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 4)
)
_CgprsCgAlarmEnable_Type = TruthValue
_CgprsCgAlarmEnable_Object = MibScalar
cgprsCgAlarmEnable = _CgprsCgAlarmEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 4, 1),
    _CgprsCgAlarmEnable_Type()
)
cgprsCgAlarmEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgAlarmEnable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgAlarmEnable.setDescription("The object controls the generation of cgprsCgAlarmNotif as follows: 'true(1)' - the generation of cgprsCgAlarmNotif notifications is enabled. 'false(2)' - the generation of cgprsCgAlarmNotif notifications is disabled.")


class _CgprsCgAlarmHistTableMax_Type(Unsigned32):
    """Custom type cgprsCgAlarmHistTableMax based on Unsigned32"""
    defaultValue = 500

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CgprsCgAlarmHistTableMax_Type.__name__ = "Unsigned32"
_CgprsCgAlarmHistTableMax_Object = MibScalar
cgprsCgAlarmHistTableMax = _CgprsCgAlarmHistTableMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 4, 2),
    _CgprsCgAlarmHistTableMax_Type()
)
cgprsCgAlarmHistTableMax.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgAlarmHistTableMax.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgAlarmHistTableMax.setDescription("Specifies the upper limit on the number of entries that the cgprsCgAlarmHistTable may contain.")
_CgprsCgAlarmHistTable_Object = MibTable
cgprsCgAlarmHistTable = _CgprsCgAlarmHistTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 4, 3)
)
if mibBuilder.loadTexts:
    cgprsCgAlarmHistTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgAlarmHistTable.setDescription("This table contains a history of all charging gateway and charging related alarms that were generated.This table is deprecated by cgprsCgGatewayGroupAlarmHistTable")
_CgprsCgAlarmHistEntry_Object = MibTableRow
cgprsCgAlarmHistEntry = _CgprsCgAlarmHistEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 4, 3, 1)
)
cgprsCgAlarmHistEntry.setIndexNames(
    (0, "CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmHistIndex"),
)
if mibBuilder.loadTexts:
    cgprsCgAlarmHistEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgAlarmHistEntry.setDescription("The information regarding a CG alarm. An entry, the oldest entry, is removed if the table is full and a new entry is created in the table to accommodate a new alarm.")


class _CgprsCgAlarmHistIndex_Type(Unsigned32):
    """Custom type cgprsCgAlarmHistIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CgprsCgAlarmHistIndex_Type.__name__ = "Unsigned32"
_CgprsCgAlarmHistIndex_Object = MibTableColumn
cgprsCgAlarmHistIndex = _CgprsCgAlarmHistIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 4, 3, 1, 1),
    _CgprsCgAlarmHistIndex_Type()
)
cgprsCgAlarmHistIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgprsCgAlarmHistIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgAlarmHistIndex.setDescription("A monotonically increasing integer for the sole purpose of indexing the charging gateway and charging related alarms. When the index reaches the maximum value it will wrap around to one.")
_CgprsCgAlarmHistType_Type = CgprsCgAlarmType
_CgprsCgAlarmHistType_Object = MibTableColumn
cgprsCgAlarmHistType = _CgprsCgAlarmHistType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 4, 3, 1, 2),
    _CgprsCgAlarmHistType_Type()
)
cgprsCgAlarmHistType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgAlarmHistType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgAlarmHistType.setDescription("Type of the GPRS charging gateway or charging related alarm.")
_CgprsCgAlarmHistAddrType_Type = InetAddressType
_CgprsCgAlarmHistAddrType_Object = MibTableColumn
cgprsCgAlarmHistAddrType = _CgprsCgAlarmHistAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 4, 3, 1, 3),
    _CgprsCgAlarmHistAddrType_Type()
)
cgprsCgAlarmHistAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgAlarmHistAddrType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgAlarmHistAddrType.setDescription("This object indicates the type of Internet address given in cgprsCgAlarmHistAddress.")
_CgprsCgAlarmHistAddress_Type = InetAddress
_CgprsCgAlarmHistAddress_Object = MibTableColumn
cgprsCgAlarmHistAddress = _CgprsCgAlarmHistAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 4, 3, 1, 4),
    _CgprsCgAlarmHistAddress_Type()
)
cgprsCgAlarmHistAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgAlarmHistAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgAlarmHistAddress.setDescription("The IP address that is used to uniquely identify the CG.")
_CgprsCgAlarmHistSeverity_Type = CiscoAlarmSeverity
_CgprsCgAlarmHistSeverity_Object = MibTableColumn
cgprsCgAlarmHistSeverity = _CgprsCgAlarmHistSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 4, 3, 1, 5),
    _CgprsCgAlarmHistSeverity_Type()
)
cgprsCgAlarmHistSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgAlarmHistSeverity.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgAlarmHistSeverity.setDescription("This object indicates the severity of the alarm.")
_CgprsCgAlarmHistInfo_Type = SnmpAdminString
_CgprsCgAlarmHistInfo_Object = MibTableColumn
cgprsCgAlarmHistInfo = _CgprsCgAlarmHistInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 4, 3, 1, 6),
    _CgprsCgAlarmHistInfo_Type()
)
cgprsCgAlarmHistInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgAlarmHistInfo.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgAlarmHistInfo.setDescription("This object provide detailed information when a GPRS charging gateway or charging related alarm is generated.")


class _CgprsCgAlarmHistLatestIndex_Type(Unsigned32):
    """Custom type cgprsCgAlarmHistLatestIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CgprsCgAlarmHistLatestIndex_Type.__name__ = "Unsigned32"
_CgprsCgAlarmHistLatestIndex_Object = MibScalar
cgprsCgAlarmHistLatestIndex = _CgprsCgAlarmHistLatestIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 4, 4),
    _CgprsCgAlarmHistLatestIndex_Type()
)
cgprsCgAlarmHistLatestIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgAlarmHistLatestIndex.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgAlarmHistLatestIndex.setDescription("The value of cgprsCgAlarmHistIndex for the most recently created entry in cgprsCgAlarmHistTable.")
_CgprsCgGatewayGroupAlarmHistTable_Object = MibTable
cgprsCgGatewayGroupAlarmHistTable = _CgprsCgGatewayGroupAlarmHistTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 4, 5)
)
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAlarmHistTable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAlarmHistTable.setDescription("This table contains a history of all charging groups and charging related alarms that were generated for the charging gateways per charging group.")
_CgprsCgGatewayGroupAlarmHistEntry_Object = MibTableRow
cgprsCgGatewayGroupAlarmHistEntry = _CgprsCgGatewayGroupAlarmHistEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 4, 5, 1)
)
cgprsCgGatewayGroupAlarmHistEntry.setIndexNames(
    (0, "CISCO-GPRS-CHARGING-MIB", "cgprsCgGroupIndex"),
    (0, "CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupAlarmHistIndex"),
)
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAlarmHistEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAlarmHistEntry.setDescription("This object indicates the information regarding a CG alarm per charging group. An entry is created in the table on receiving a charging gateway alarm per charging group. A CG alarm can be received for scenarios described by CgprsCgAlarmType. An entry, the oldest entry, is removed if the table is full and a new entry is created in the table to accommodate a new alarm.")


class _CgprsCgGatewayGroupAlarmHistIndex_Type(Unsigned32):
    """Custom type cgprsCgGatewayGroupAlarmHistIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CgprsCgGatewayGroupAlarmHistIndex_Type.__name__ = "Unsigned32"
_CgprsCgGatewayGroupAlarmHistIndex_Object = MibTableColumn
cgprsCgGatewayGroupAlarmHistIndex = _CgprsCgGatewayGroupAlarmHistIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 4, 5, 1, 1),
    _CgprsCgGatewayGroupAlarmHistIndex_Type()
)
cgprsCgGatewayGroupAlarmHistIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAlarmHistIndex.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAlarmHistIndex.setDescription("This object indicates a monotonically increasing integer for the sole purpose of indexing the charging gateway and charging related alarms in a charging group. When the index reaches the maximum value it will wrap around to one.")
_CgprsCgGatewayGroupAlarmHistType_Type = CgprsCgAlarmType
_CgprsCgGatewayGroupAlarmHistType_Object = MibTableColumn
cgprsCgGatewayGroupAlarmHistType = _CgprsCgGatewayGroupAlarmHistType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 4, 5, 1, 2),
    _CgprsCgGatewayGroupAlarmHistType_Type()
)
cgprsCgGatewayGroupAlarmHistType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAlarmHistType.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAlarmHistType.setDescription("This object indicates the type of GPRS, charging gateway or charging related alarm.")
_CgprsCgGatewayGroupAlarmHistAddrType_Type = InetAddressType
_CgprsCgGatewayGroupAlarmHistAddrType_Object = MibTableColumn
cgprsCgGatewayGroupAlarmHistAddrType = _CgprsCgGatewayGroupAlarmHistAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 4, 5, 1, 3),
    _CgprsCgGatewayGroupAlarmHistAddrType_Type()
)
cgprsCgGatewayGroupAlarmHistAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAlarmHistAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAlarmHistAddrType.setDescription("This object indicates the type of Internet address given in cgprsCgGatewayGroupAlarmHistAddress.")
_CgprsCgGatewayGroupAlarmHistAddress_Type = InetAddress
_CgprsCgGatewayGroupAlarmHistAddress_Object = MibTableColumn
cgprsCgGatewayGroupAlarmHistAddress = _CgprsCgGatewayGroupAlarmHistAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 4, 5, 1, 4),
    _CgprsCgGatewayGroupAlarmHistAddress_Type()
)
cgprsCgGatewayGroupAlarmHistAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAlarmHistAddress.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAlarmHistAddress.setDescription("This object indicates the IP address that is used to uniquely identify the CG.")
_CgprsCgGatewayGroupAlarmHistSeverity_Type = CiscoAlarmSeverity
_CgprsCgGatewayGroupAlarmHistSeverity_Object = MibTableColumn
cgprsCgGatewayGroupAlarmHistSeverity = _CgprsCgGatewayGroupAlarmHistSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 4, 5, 1, 5),
    _CgprsCgGatewayGroupAlarmHistSeverity_Type()
)
cgprsCgGatewayGroupAlarmHistSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAlarmHistSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAlarmHistSeverity.setDescription("This object indicates the severity of the alarm.")
_CgprsCgGatewayGroupAlarmHistInfo_Type = SnmpAdminString
_CgprsCgGatewayGroupAlarmHistInfo_Object = MibTableColumn
cgprsCgGatewayGroupAlarmHistInfo = _CgprsCgGatewayGroupAlarmHistInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 4, 5, 1, 6),
    _CgprsCgGatewayGroupAlarmHistInfo_Type()
)
cgprsCgGatewayGroupAlarmHistInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAlarmHistInfo.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAlarmHistInfo.setDescription("This object provides detailed information when a GPRS charging gateway or charging related alarm is generated.")
_CgprsCgGatewayGroupAlarmEnable_Type = TruthValue
_CgprsCgGatewayGroupAlarmEnable_Object = MibScalar
cgprsCgGatewayGroupAlarmEnable = _CgprsCgGatewayGroupAlarmEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 4, 6),
    _CgprsCgGatewayGroupAlarmEnable_Type()
)
cgprsCgGatewayGroupAlarmEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAlarmEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAlarmEnable.setDescription("The object controls the generation of cgprsCgGatewayGroupAlarmNotif as follows: 'true(1)' - the generation of cgprsCgGatewayGroupAlarmNotif notifications is enabled. 'false(2)' - the generation of cgprsCgGatewayGroupAlarmNotif notifications is disabled.")
_CiscoGprsChargingStatus_ObjectIdentity = ObjectIdentity
ciscoGprsChargingStatus = _CiscoGprsChargingStatus_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 5)
)
_CgprsCgActiveChgGatewayAddrType_Type = InetAddressType
_CgprsCgActiveChgGatewayAddrType_Object = MibScalar
cgprsCgActiveChgGatewayAddrType = _CgprsCgActiveChgGatewayAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 5, 1),
    _CgprsCgActiveChgGatewayAddrType_Type()
)
cgprsCgActiveChgGatewayAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgActiveChgGatewayAddrType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgActiveChgGatewayAddrType.setDescription("This object specifies the address type of the active charging gateway. This object is deprecated by cgprsCgGatewayGroupStatusAddrType.")
_CgprsCgActiveChgGatewayAddress_Type = InetAddress
_CgprsCgActiveChgGatewayAddress_Object = MibScalar
cgprsCgActiveChgGatewayAddress = _CgprsCgActiveChgGatewayAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 5, 2),
    _CgprsCgActiveChgGatewayAddress_Type()
)
cgprsCgActiveChgGatewayAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgActiveChgGatewayAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgActiveChgGatewayAddress.setDescription("This object specifies the address of the active charging gateway. The type of address will be represented by cgprsCgActiveChgGatewayAddrType. This object is deprecated by cgprsCgGatewayGroupStatusActiveCgAddr.")
_CgprsCgOldChgGatewayAddress_Type = InetAddress
_CgprsCgOldChgGatewayAddress_Object = MibScalar
cgprsCgOldChgGatewayAddress = _CgprsCgOldChgGatewayAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 5, 3),
    _CgprsCgOldChgGatewayAddress_Type()
)
cgprsCgOldChgGatewayAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgOldChgGatewayAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgOldChgGatewayAddress.setDescription("This object specifies the address of the previous active charging gateway. The type of address will same as the one present in cgprsCgActiveChgGatewayAddrType. This object is deprecated by cgprsCgGatewayGroupStatusOldCgAddr.")
_CgprsCgGatewayGroupStatusTable_Object = MibTable
cgprsCgGatewayGroupStatusTable = _CgprsCgGatewayGroupStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 5, 4)
)
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupStatusTable.setDescription("Charging gateway table. The table contains a list of currently active and previous active charging gateways.")
_CgprsCgGatewayGroupStatusEntry_Object = MibTableRow
cgprsCgGatewayGroupStatusEntry = _CgprsCgGatewayGroupStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 5, 4, 1)
)
cgprsCgGatewayGroupStatusEntry.setIndexNames(
    (0, "CISCO-GPRS-CHARGING-MIB", "cgprsCgGroupIndex"),
)
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupStatusEntry.setDescription("A conceptual row in the cgprsCgGatewayGroupStatusTable.")
_CgprsCgGatewayGroupStatusAddrType_Type = InetAddressType
_CgprsCgGatewayGroupStatusAddrType_Object = MibTableColumn
cgprsCgGatewayGroupStatusAddrType = _CgprsCgGatewayGroupStatusAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 5, 4, 1, 1),
    _CgprsCgGatewayGroupStatusAddrType_Type()
)
cgprsCgGatewayGroupStatusAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupStatusAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupStatusAddrType.setDescription("This object indicates the address type of the active charging gateway.")
_CgprsCgGatewayGroupStatusActiveCgAddr_Type = InetAddress
_CgprsCgGatewayGroupStatusActiveCgAddr_Object = MibTableColumn
cgprsCgGatewayGroupStatusActiveCgAddr = _CgprsCgGatewayGroupStatusActiveCgAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 5, 4, 1, 2),
    _CgprsCgGatewayGroupStatusActiveCgAddr_Type()
)
cgprsCgGatewayGroupStatusActiveCgAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupStatusActiveCgAddr.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupStatusActiveCgAddr.setDescription("This object indicates the address of the active charging gateway. The type of address will be represented by cgprsCgGatewayGroupStatusAddrType")
_CgprsCgGatewayGroupStatusOldCgAddr_Type = InetAddress
_CgprsCgGatewayGroupStatusOldCgAddr_Object = MibTableColumn
cgprsCgGatewayGroupStatusOldCgAddr = _CgprsCgGatewayGroupStatusOldCgAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 1, 5, 4, 1, 3),
    _CgprsCgGatewayGroupStatusOldCgAddr_Type()
)
cgprsCgGatewayGroupStatusOldCgAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupStatusOldCgAddr.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupStatusOldCgAddr.setDescription("This object indicates the address of the previous active charging gateway. The type of address will same as the one present in cgprsCgGatewayGroupStatusAddrType.")
_CiscoGprsCharNotifPrefix_ObjectIdentity = ObjectIdentity
ciscoGprsCharNotifPrefix = _CiscoGprsCharNotifPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 2)
)
_CiscoGprsCharNotifs_ObjectIdentity = ObjectIdentity
ciscoGprsCharNotifs = _CiscoGprsCharNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 2, 0)
)
_CiscoGprsCharMIBConformances_ObjectIdentity = ObjectIdentity
ciscoGprsCharMIBConformances = _CiscoGprsCharMIBConformances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3)
)
_CgprsCgMIBCompliances_ObjectIdentity = ObjectIdentity
cgprsCgMIBCompliances = _CgprsCgMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 1)
)
_CgprsCgMIBGroups_ObjectIdentity = ObjectIdentity
cgprsCgMIBGroups = _CgprsCgMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2)
)
cgprsCgGroupEntry.registerAugmentions(
    ("CISCO-GPRS-CHARGING-MIB",
     "cgprsCgGatewayGroupStatisticsEntry")
)
cgprsCgGatewayGroupStatisticsEntry.setIndexNames(*cgprsCgGroupEntry.getIndexNames())

# Managed Objects groups

cgprsCgMIBConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 1)
)
cgprsCgMIBConfigGroup.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayAddrType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayAddr"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayRowStatus"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgOperStatus"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgLinkState"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrLocalSeqNumEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrNodeIdEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgFlowControlEcho"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrPktsStatEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrNonPrimaryEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrAggreLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTransInterval"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPktsQSize"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPathRequest"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgContainerVolThresh"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMapDataTos"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPathProtocol"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgServerSwitchTimeout"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgConditionLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGtpPrimePort"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgN3BufferSize"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgChargeForRoamersOnly"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeMaxEntries"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeNextIndex"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeRowStatus"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeHour"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeMin"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeSec"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBConfigGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsCgMIBConfigGroup.setDescription("A collection of objects providing charging related configuration.")

cgprsCgMIBStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 2)
)
cgprsCgMIBStatsGroup.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgDownTimes"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgAccPtNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOpenedNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrClosedNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgContainerNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPendingMsgNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgSentMsgNum"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBStatsGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsCgMIBStatsGroup.setDescription("A collection of objects providing charging related statistics.")

cgprsCgMIBAlarmsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 3)
)
cgprsCgMIBAlarmsGroup.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmHistTableMax"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmHistType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmHistAddrType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmHistAddress"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmHistSeverity"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmHistInfo"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBAlarmsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgMIBAlarmsGroup.setDescription("A collection of objects providing information about the charging gateway and charging related alarms. This group is obsoleted by cgprsCgMIBAlarmsGroupRev1.")

cgprsCgMIBConfigGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 5)
)
cgprsCgMIBConfigGroupRev1.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayAddrType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayAddr"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayRowStatus"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgOperStatus"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgLinkState"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrLocalSeqNumEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrNodeIdEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgFlowControlEcho"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrPktsStatEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrNonPrimaryEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrAggreLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTransInterval"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPktsQSize"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPathRequest"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgContainerVolThresh"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMapDataTos"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPathProtocol"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgServerSwitchTimeout"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgConditionLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGtpPrimePort"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgN3BufferSize"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgChargeForRoamersOnly"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeMaxEntries"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeNextIndex"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeRowStatus"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeHour"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeMin"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeSec"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgClearCdrPartialCdr"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgSgsnChangeLimit"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBConfigGroupRev1.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsCgMIBConfigGroupRev1.setDescription("A collection of objects providing charging related configuration. This group is deprecated by cgprsCgMIBConfigGroupRev2.")

cgprsCgMIBStatsGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 6)
)
cgprsCgMIBStatsGroupRev1.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgDownTimes"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgAccPtNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOpenedNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrClosedNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgContainerNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPendingMsgNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgSentMsgNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTotalCdrOpened"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTotalContainerCreated"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBStatsGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgMIBStatsGroupRev1.setDescription("A collection of objects providing information about the charging gateway and charging related alarms.")

cgprsCgMIBConfigGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 7)
)
cgprsCgMIBConfigGroupRev2.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayAddrType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayAddr"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayRowStatus"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgOperStatus"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgLinkState"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrLocalSeqNumEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrNodeIdEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgFlowControlEcho"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrPktsStatEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrAggreLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTransInterval"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPktsQSize"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPathRequest"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgContainerVolThresh"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMapDataTos"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPathProtocol"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgServerSwitchTimeout"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgConditionLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGtpPrimePort"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgN3BufferSize"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgChargeForRoamersOnly"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeMaxEntries"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeNextIndex"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeRowStatus"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeHour"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeMin"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeSec"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgClearCdrPartialCdr"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrSgsnChangeLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgSgsnChangeLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgRelease"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGtpShortHeaderEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTransFormNumRespEnable"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBConfigGroupRev2.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgMIBConfigGroupRev2.setDescription("A collection of objects providing charging related configuration.")

cgprsCgMIBAlarmsGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 8)
)
cgprsCgMIBAlarmsGroupRev1.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmHistTableMax"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmHistType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmHistAddrType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmHistAddress"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmHistSeverity"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmHistInfo"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmHistLatestIndex"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBAlarmsGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgMIBAlarmsGroupRev1.setDescription("A collection of objects providing information about the charging gateway and charging related alarms. This group is obsoleted by cgprsCgMIBAlarmsGroupRev2")

cgprsCgMIBConfigGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 9)
)
cgprsCgMIBConfigGroupRev3.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayAddrType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayAddr"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayRowStatus"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgOperStatus"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgLinkState"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrLocalSeqNumEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrNodeIdEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgFlowControlEcho"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrPktsStatEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrAggreLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTransInterval"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPktsQSize"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPathRequest"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgContainerVolThresh"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMapDataTos"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPathProtocol"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgServerSwitchTimeout"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgConditionLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGtpPrimePort"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgN3BufferSize"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgChargeForRoamersOnly"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeMaxEntries"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeNextIndex"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeRowStatus"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeHour"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeMin"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeSec"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgClearCdrPartialCdr"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrSgsnChangeLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgRelease"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGtpShortHeaderEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTransFormNumRespEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgContainerTimeLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileRowStatus"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileDesc"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileCategory"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileCdrSuppress"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileVolumeLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileVolumeLimitReset"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileDurLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileDurLimitReset"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileTariffTime"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileSgsnChange"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileMapNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileMapOverride"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileMapTrusted"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgChargingCharReject"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgServiceMode"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPartialCdrGenEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgSwitchOverPriority"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCharSelectionMode"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgReconnect"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPtcEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPtcPossiblyDupEnable"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBConfigGroupRev3.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgMIBConfigGroupRev3.setDescription("A collection of objects providing charging related configuration.")

cgprsCgMIBStatsGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 11)
)
cgprsCgMIBStatsGroupRev2.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgDownTimes"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgAccPtNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOpenedNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrClosedNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgContainerNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPendingMsgNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgSentMsgNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTotalCdrOpened"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTotalContainerCreated"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBStatsGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgMIBStatsGroupRev2.setDescription("A collection of objects providing charging related statistics.")

cgprsCgMIBStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 12)
)
cgprsCgMIBStatusGroup.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgActiveChgGatewayAddrType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgActiveChgGatewayAddress"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgOldChgGatewayAddress"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBStatusGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgMIBStatusGroup.setDescription("A collection of objects providing charging related status.")

cgprsCgMIBConfigGroupR60 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 13)
)
cgprsCgMIBConfigGroupR60.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionServiceRecord"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPartialCdrGenEnableAll"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileCdrSuppressPrepaid"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentDccaProfile"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentPostTime"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentPostValTime"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentPostVolume"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentRulebaseId"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionApn"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionVirtualApn"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionApnSelMode"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionDynamicAddr"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionNip"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionPdpAddress"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionPdpType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionSerMsisdn"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionSgsnPlmn"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionCamelCharInfo"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionImeisv"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionMsTimeZone"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionRatType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionUserLocInfo"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBConfigGroupR60.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgMIBConfigGroupR60.setDescription("A collection of objects added as part of GGSN release R6.0.")

cgprsCgMIBStatusGroupR60 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 14)
)
cgprsCgMIBStatusGroupR60.setObjects(
    ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTotalServiceRecords")
)
if mibBuilder.loadTexts:
    cgprsCgMIBStatusGroupR60.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgMIBStatusGroupR60.setDescription("A collection of status object added as part of GGSN release R6.0.")

cgprsCgMIBConfigProfileChangeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 15)
)
cgprsCgMIBConfigProfileChangeGroup.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentPostQosChange"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentPostSgsnChange"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentPostRatChange"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentPostPlmnChange"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileStorageType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgServiceRecordIncludeRat"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgServiceRecordIncludePlmn"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBConfigProfileChangeGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgMIBConfigProfileChangeGroup.setDescription("A collection of objects providing charging related configuration. This is deprecated by cgprsCgMIBConfigProfileChangeGroupRev1.")

cgprsCgMIBConfigGroupRev4 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 16)
)
cgprsCgMIBConfigGroupRev4.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayAddrType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayAddr"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayRowStatus"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgOperStatus"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgLinkState"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrLocalSeqNumEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrNodeIdEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgFlowControlEcho"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrPktsStatEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrAggreLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTransInterval"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPktsQSize"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPathRequest"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgContainerVolThresh"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMapDataTos"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPathProtocol"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgServerSwitchTimeout"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgConditionLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGtpPrimePort"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgN3BufferSize"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgChargeForRoamersOnly"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeMaxEntries"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeNextIndex"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeRowStatus"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeHour"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeMin"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeSec"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgClearCdrPartialCdr"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrSgsnChangeLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgRelease"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGtpShortHeaderEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTransFormNumRespEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgContainerTimeLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileRowStatus"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileDesc"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileCategory"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileCdrSuppress"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileVolumeLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileVolumeLimitReset"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileDurLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileDurLimitReset"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileTariffTime"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileSgsnChange"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileMapNumber"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileMapOverride"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileMapTrusted"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgChargingCharReject"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgServiceMode"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPartialCdrGenEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgSwitchOverPriority"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCharSelectionMode"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgReconnect"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPtcEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPtcPossiblyDupEnable"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBConfigGroupRev4.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgMIBConfigGroupRev4.setDescription("A collection of objects providing charging related configurations.")

cgprsCgMIBExtConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 17)
)
cgprsCgMIBExtConfigGroup.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionServiceRecord"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPartialCdrGenEnableAll"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileCdrSuppressPrepaid"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentDccaProfile"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentPostTime"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentPostValidityTime"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentPostVolume"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentRulebaseId"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionApn"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionVirtualApn"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionApnSelMode"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionDynamicAddr"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionNip"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionPdpAddress"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionPdpType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionSerMsisdn"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionSgsnPlmn"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionCamelCharInfo"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionImeisv"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionMsTimeZone"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionRatType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionUserLocInfo"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBExtConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgMIBExtConfigGroup.setDescription("A collection of status objects.")

cgprsCgMIBConfigGroupR80 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 18)
)
cgprsCgMIBConfigGroupR80.setObjects(
    ("CISCO-GPRS-CHARGING-MIB", "cgprsCgChargingSrcInterface")
)
if mibBuilder.loadTexts:
    cgprsCgMIBConfigGroupR80.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgMIBConfigGroupR80.setDescription("Collection of objects added as part of GGSN R8.0 release.")

cgprsCgMIBConfigProfileChangeGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 19)
)
cgprsCgMIBConfigProfileChangeGroupRev1.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentPostQosChange"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentPostSgsnChange"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentPostRatChange"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentPostPlmnChange"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentPostUserLocChange"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileStorageType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgServiceRecordIncludeRat"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgServiceRecordIncludePlmn"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgServiceRecordIncludeUserLocInfo"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBConfigProfileChangeGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgMIBConfigProfileChangeGroupRev1.setDescription("A collection of objects providing charging related configuration.")

cgprsCgMIBConfigGroupR90 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 20)
)
cgprsCgMIBConfigGroupR90.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayIpAddrType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayIpAddr"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayOperStatus"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayLinkState"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGateway"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayIpRowStatus"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGroupIscsi"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGroupServiceMode"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGroupSwitchOverPriority"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGroupRowStatus"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBConfigGroupR90.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgMIBConfigGroupR90.setDescription("Collection of objects added as part of GGSN R9.0 release.")

cgprsCgMIBStatsGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 21)
)
cgprsCgMIBStatsGroupRev3.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupCgDownTimes"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupAccPtNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupCdrOpenedNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupCdrClosedNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupContainerNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupServiceRecordsNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupPendingMsgNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupCdrPendingMsgIscsiNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupCdrPendingMsgCgPathNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupCdrPendingMsgMaintNum"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupTotalCdrOpened"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupTotalContainerCreated"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupTotalServiceRecords"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupTotalSentMsg"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupTotalSentMsgToIscsi"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupTotalSentMsgToCg"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBStatsGroupRev3.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgMIBStatsGroupRev3.setDescription("A collection of objects providing charging related statistics.")

cgprsCgMIBAlarmsGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 22)
)
cgprsCgMIBAlarmsGroupRev2.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupAlarmEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmHistTableMax"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupAlarmHistType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupAlarmHistAddrType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupAlarmHistAddress"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupAlarmHistSeverity"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupAlarmHistInfo"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBAlarmsGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgMIBAlarmsGroupRev2.setDescription("A collection of objects providing information about the charging gateway and charging related alarms.")

cgprsCgMIBStatusGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 23)
)
cgprsCgMIBStatusGroupRev1.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupStatusAddrType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupStatusActiveCgAddr"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupStatusOldCgAddr"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBStatusGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgMIBStatusGroupRev1.setDescription("A collection of objects providing charging related status.")

cgprsCgMIBConfigGroupRev5 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 24)
)
cgprsCgMIBConfigGroupRev5.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrLocalSeqNumEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrNodeIdEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgFlowControlEcho"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrPktsStatEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrAggreLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTransInterval"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPktsQSize"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPathRequest"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgContainerVolThresh"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMapDataTos"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPathProtocol"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgServerSwitchTimeout"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgConditionLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGtpPrimePort"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgN3BufferSize"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgChargeForRoamersOnly"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeMaxEntries"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeNextIndex"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeRowStatus"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeHour"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeMin"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTariffTimeSec"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgClearCdrPartialCdr"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrSgsnChangeLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgRelease"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGtpShortHeaderEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgTransFormNumRespEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgContainerTimeLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileRowStatus"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileDesc"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileCategory"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileCdrSuppress"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileVolumeLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileVolumeLimitReset"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileDurLimit"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileDurLimitReset"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileTariffTime"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileSgsnChange"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileMapNumber"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileMapOverride"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileMapTrusted"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgChargingCharReject"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPartialCdrGenEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCharSelectionMode"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgReconnect"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPtcEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPtcPossiblyDupEnable"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBConfigGroupRev5.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgMIBConfigGroupRev5.setDescription("A collection of objects providing charging related configurations.")

cgprsCgMIBConfigGroupR100 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 26)
)
cgprsCgMIBConfigGroupR100.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionServiceRecord"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPartialCdrGenEnableAll"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileCdrSuppressPrepaid"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentPostTime"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentPostValidityTime"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentPostVolume"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentRulebaseId"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionApn"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionVirtualApn"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionApnSelMode"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionDynamicAddr"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionNip"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionPdpAddress"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionPdpType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionSerMsisdn"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionSgsnPlmn"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionCamelCharInfo"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionImeisv"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionMsTimeZone"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionRatType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionUserLocInfo"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentDccaProfileRowStatus"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBConfigGroupR100.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsCgMIBConfigGroupR100.setDescription("A collection of charging related configuration objects for GGSN 10.0 release. This group is deprecated and replaced by cgprsCgMIBConfigGroupR100Rev1.")

cgprsCgMIBConfigGroupR100Rev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 27)
)
cgprsCgMIBConfigGroupR100Rev1.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionServiceRecord"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgPartialCdrGenEnableAll"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileCdrSuppressPrepaid"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentPostTime"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentPostValidityTime"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentPostVolume"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentRulebaseId"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionApn"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionVirtualApn"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionApnSelMode"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionDynamicAddr"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionNip"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionPdpAddress"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionPdpType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionSerMsisdn"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionSgsnPlmn"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionCamelCharInfo"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionImeisv"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionMsTimeZone"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionRatType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgCdrOptionUserLocInfo"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentDccaProfileRowStatus"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileContentDccaProfileWeight"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBConfigGroupR100Rev1.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgMIBConfigGroupR100Rev1.setDescription("A collection of charging related configuration objects for GGSN 10.0 release.")

cgprsCgMIBConfigProfileChangeGroupRev1Sup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 28)
)
cgprsCgMIBConfigProfileChangeGroupRev1Sup1.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgProfileScdrEnable"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgScdrEnable"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBConfigProfileChangeGroupRev1Sup1.setStatus("current")
if mibBuilder.loadTexts:
    cgprsCgMIBConfigProfileChangeGroupRev1Sup1.setDescription("A collection of objects providing charging related configuration.")


# Notification objects

cgprsCgAlarmNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 2, 0, 1)
)
cgprsCgAlarmNotif.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmHistType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmHistAddrType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmHistAddress"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmHistSeverity"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmHistInfo"))
)
if mibBuilder.loadTexts:
    cgprsCgAlarmNotif.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsCgAlarmNotif.setDescription("A cgprsCgAlarmNotif signifies that a GPRS related alarm is detected in the managed system. This alarm is sent after an entry has been added to cgprsCgAlarmHistTable or cgprsCgGatewayGroupAlarmHistTable. This notification is deprecated by cgprsCgGatewayGroupAlarmNotif")

cgprsCgGatewaySwitchoverNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 2, 0, 2)
)
cgprsCgGatewaySwitchoverNotif.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgActiveChgGatewayAddrType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgActiveChgGatewayAddress"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgOldChgGatewayAddress"))
)
if mibBuilder.loadTexts:
    cgprsCgGatewaySwitchoverNotif.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsCgGatewaySwitchoverNotif.setDescription("A notification of this type is generated when the charging gateway is switched, the new charging gateway is identified by cgprsCgActiveChgGatewayAddress and the old charging gateway is identified by cgprsCgOldChgGatewayAddress. The switchover will happen according to the value set in cgprsCgGroupSwitchOverTime and the selection of the new CG will be according to the value set in cgprsCgSwitchOverPriority. Note: Selection of new CG based on the value set in cgprsCgSwitchOverPriority is only true for default charging gateway group, for other charging gateway groups including defualt charging gateway group it can be determined by the value set in cgprsCgGroupSwitchOverPriority. This notification is deprecated by cgprsCgGatewayGroupSwitchoverNotif")

cgprsCgInServiceModeNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 2, 0, 3)
)
if mibBuilder.loadTexts:
    cgprsCgInServiceModeNotif.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsCgInServiceModeNotif.setDescription("A notification of this type is generated when the GGSN charging function is in normal mode. This can be identified by cgprsCgServiceMode object for default charging gateway group whereas for other charging groups, including default charging gateway group it can be identfied by cgprsCgGroupServiceMode. This notification is deprecated by cgprsCgGatewayGroupInServiceModeNotif")

cgprsCgMaintenanceModeNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 2, 0, 4)
)
if mibBuilder.loadTexts:
    cgprsCgMaintenanceModeNotif.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsCgMaintenanceModeNotif.setDescription("A notification of this type is generated when the GGSN charging function is in maintenance mode. This can be identified by cgprsCgServiceMode object for default charging gateway group whereas for other charging groups, including default charging gateway group it can be identfied by cgprsCgGroupServiceMode. This notification is deprecated by cgprsCgGatewayGroupMaintenanceModeNotif")

cgprsCgGatewayGroupAlarmNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 2, 0, 5)
)
cgprsCgGatewayGroupAlarmNotif.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupAlarmHistType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupAlarmHistAddrType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupAlarmHistAddress"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupAlarmHistSeverity"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupAlarmHistInfo"))
)
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAlarmNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupAlarmNotif.setDescription("A cgprsCgGroupAlarmNotif signifies that a GPRS related alarm is detected in the managed system. This alarm is sent after an entry has been added to cgprsCgGatewayGroupAlarmHistTable.")

cgprsCgGatewayGroupSwitchoverNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 2, 0, 6)
)
cgprsCgGatewayGroupSwitchoverNotif.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupStatusAddrType"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupStatusActiveCgAddr"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupStatusOldCgAddr"))
)
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupSwitchoverNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupSwitchoverNotif.setDescription("A notification of this type is generated when the charging gateway is switched, the new charging gateway is identified by cgprsCgGatewayGroupStatusActiveCgAddr and the old charging gateway is identified by cgprsCgGatewayGroupStatusOldCgAddr.")

cgprsCgGatewayGroupInServiceModeNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 2, 0, 7)
)
cgprsCgGatewayGroupInServiceModeNotif.setObjects(
    ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGroupServiceMode")
)
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupInServiceModeNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupInServiceModeNotif.setDescription("The cgprsCgGatewayGroupInServiceModeNotif notification is generated when the charging group state transitions to in-service mode, identified by the object cgprsCgGroupServiceMode")

cgprsCgGatewayGroupMaintenanceModeNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 2, 0, 8)
)
cgprsCgGatewayGroupMaintenanceModeNotif.setObjects(
    ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGroupServiceMode")
)
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupMaintenanceModeNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cgprsCgGatewayGroupMaintenanceModeNotif.setDescription("The cgprsCgGatewayGroupMaintenanceModeNotif notification is generated when the charging group state transitions to maintenance mode, identified by the object cgprsCgGroupServiceMode")


# Notifications groups

cgprsCgMIBNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 4)
)
cgprsCgMIBNotifGroup.setObjects(
    ("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmNotif")
)
if mibBuilder.loadTexts:
    cgprsCgMIBNotifGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsCgMIBNotifGroup.setDescription("A collection of notification.")

cgprsCgMIBNotifGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 10)
)
cgprsCgMIBNotifGroupRev1.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgAlarmNotif"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewaySwitchoverNotif"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgInServiceModeNotif"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMaintenanceModeNotif"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBNotifGroupRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsCgMIBNotifGroupRev1.setDescription("A collection of notification.")

cgprsCgMIBNotifGroupRev2 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 2, 25)
)
cgprsCgMIBNotifGroupRev2.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupAlarmNotif"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupSwitchoverNotif"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupInServiceModeNotif"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgGatewayGroupMaintenanceModeNotif"))
)
if mibBuilder.loadTexts:
    cgprsCgMIBNotifGroupRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cgprsCgMIBNotifGroupRev2.setDescription("A collection of notification.")


# Agent capabilities


# Module compliance

cgprsCgCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 1, 1)
)
cgprsCgCompliance.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroup"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatsGroup"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBAlarmsGroup"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBNotifGroup"))
)
if mibBuilder.loadTexts:
    cgprsCgCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    cgprsCgCompliance.setDescription("The compliance statement for entities which implement the CISCO GPRS CHARGING MIB.")

cgprsCgComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 1, 2)
)
cgprsCgComplianceRev1.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatsGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBAlarmsGroup"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBNotifGroup"))
)
if mibBuilder.loadTexts:
    cgprsCgComplianceRev1.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    cgprsCgComplianceRev1.setDescription("The compliance statement for entities which implement the CISCO GPRS CHARGING MIB. This is deprecated by cgprsCgComplianceRev2.")

cgprsCgComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 1, 3)
)
cgprsCgComplianceRev2.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupRev2"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatsGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBAlarmsGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBNotifGroup"))
)
if mibBuilder.loadTexts:
    cgprsCgComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsCgComplianceRev2.setDescription("The compliance statement for entities which implement the CISCO GPRS CHARGING MIB.")

cgprsCgComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 1, 4)
)
cgprsCgComplianceRev3.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupRev3"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatsGroupRev2"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBAlarmsGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBNotifGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatusGroup"))
)
if mibBuilder.loadTexts:
    cgprsCgComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsCgComplianceRev3.setDescription("The compliance statement for entities which implement the CISCO GPRS CHARGING MIB.")

cgprsCgComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 1, 5)
)
cgprsCgComplianceRev4.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupRev3"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatsGroupRev2"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBAlarmsGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBNotifGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatusGroup"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupR60"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatusGroupR60"))
)
if mibBuilder.loadTexts:
    cgprsCgComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsCgComplianceRev4.setDescription("The compliance statement for entities which implement the CISCO GPRS CHARGING MIB.")

cgprsCgComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 1, 6)
)
cgprsCgComplianceRev5.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupRev3"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatsGroupRev2"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBAlarmsGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBNotifGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatusGroup"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupR60"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatusGroupR60"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigProfileChangeGroup"))
)
if mibBuilder.loadTexts:
    cgprsCgComplianceRev5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsCgComplianceRev5.setDescription("The compliance statement for entities which implement the CISCO GPRS CHARGING MIB.")

cgprsCgComplianceRev6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 1, 7)
)
cgprsCgComplianceRev6.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupRev4"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatsGroupRev2"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBAlarmsGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBNotifGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatusGroup"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatusGroupR60"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBExtConfigGroup"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigProfileChangeGroup"))
)
if mibBuilder.loadTexts:
    cgprsCgComplianceRev6.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsCgComplianceRev6.setDescription("The compliance statement for entities which implement the CISCO GPRS CHARGING MIB. This is deprecated by cgprsCgComplianceRev7.")

cgprsCgComplianceRev7 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 1, 8)
)
cgprsCgComplianceRev7.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupRev4"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatsGroupRev2"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBAlarmsGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBNotifGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatusGroup"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatusGroupR60"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBExtConfigGroup"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupR80"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigProfileChangeGroup"))
)
if mibBuilder.loadTexts:
    cgprsCgComplianceRev7.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsCgComplianceRev7.setDescription("The compliance statement for entities which implement the CISCO GPRS CHARGING MIB. This is deprecated by cgprsCgComplianceRev8.")

cgprsCgComplianceRev8 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 1, 9)
)
cgprsCgComplianceRev8.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupRev4"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatsGroupRev2"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBAlarmsGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBNotifGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatusGroup"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatusGroupR60"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBExtConfigGroup"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupR80"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigProfileChangeGroupRev1"))
)
if mibBuilder.loadTexts:
    cgprsCgComplianceRev8.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsCgComplianceRev8.setDescription("The compliance statement for entities which implement the CISCO GPRS CHARGING MIB. This is deprecated by cgprsCgComplianceRev9.")

cgprsCgComplianceRev9 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 1, 10)
)
cgprsCgComplianceRev9.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupRev5"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatsGroupRev2"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBAlarmsGroupRev2"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBNotifGroupRev2"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatusGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatusGroupR60"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBExtConfigGroup"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupR80"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupR90"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatsGroupRev3"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigProfileChangeGroupRev1"))
)
if mibBuilder.loadTexts:
    cgprsCgComplianceRev9.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsCgComplianceRev9.setDescription("The compliance statement for entities which implement the CISCO GPRS CHARGING MIB. This is deprecated by cgprsCgComplianceRev10.")

cgprsCgComplianceRev10 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 1, 11)
)
cgprsCgComplianceRev10.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupRev5"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatsGroupRev2"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBAlarmsGroupRev2"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBNotifGroupRev2"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatusGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatusGroupR60"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupR80"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupR90"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatsGroupRev3"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigProfileChangeGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupR100"))
)
if mibBuilder.loadTexts:
    cgprsCgComplianceRev10.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsCgComplianceRev10.setDescription("The compliance statement for entities which implement the CISCO GPRS CHARGING MIB. This compliance is deprecated and replaced by cgprsCgComplianceRev11.")

cgprsCgComplianceRev11 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 1, 12)
)
cgprsCgComplianceRev11.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupRev5"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatsGroupRev2"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBAlarmsGroupRev2"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBNotifGroupRev2"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatusGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatusGroupR60"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupR80"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupR90"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatsGroupRev3"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigProfileChangeGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupR100Rev1"))
)
if mibBuilder.loadTexts:
    cgprsCgComplianceRev11.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsCgComplianceRev11.setDescription("The compliance statement for entities which implement the CISCO GPRS CHARGING MIB.")

cgprsCgComplianceRev12 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 192, 3, 1, 13)
)
cgprsCgComplianceRev12.setObjects(
      *(("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupRev5"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatsGroupRev2"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBAlarmsGroupRev2"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBNotifGroupRev2"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatusGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatusGroupR60"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupR80"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupR90"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBStatsGroupRev3"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigProfileChangeGroupRev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigGroupR100Rev1"),
        ("CISCO-GPRS-CHARGING-MIB", "cgprsCgMIBConfigProfileChangeGroupRev1Sup1"))
)
if mibBuilder.loadTexts:
    cgprsCgComplianceRev12.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cgprsCgComplianceRev12.setDescription("The compliance statement for entities which implement the CISCO GPRS CHARGING MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-GPRS-CHARGING-MIB",
    **{"CgprsCgAlarmType": CgprsCgAlarmType,
       "CgprsCgGatewayType": CgprsCgGatewayType,
       "ciscoGprsChargingMIB": ciscoGprsChargingMIB,
       "ciscoGprsChargingMIBObjects": ciscoGprsChargingMIBObjects,
       "ciscoGprsChargingConfig": ciscoGprsChargingConfig,
       "cgprsCgEnable": cgprsCgEnable,
       "cgprsCgCdrLocalSeqNumEnable": cgprsCgCdrLocalSeqNumEnable,
       "cgprsCgCdrNodeIdEnable": cgprsCgCdrNodeIdEnable,
       "cgprsCgFlowControlEcho": cgprsCgFlowControlEcho,
       "cgprsCgCdrPktsStatEnable": cgprsCgCdrPktsStatEnable,
       "cgprsCgCdrNonPrimaryEnable": cgprsCgCdrNonPrimaryEnable,
       "cgprsCgCdrAggreLimit": cgprsCgCdrAggreLimit,
       "cgprsCgTransInterval": cgprsCgTransInterval,
       "cgprsCgPktsQSize": cgprsCgPktsQSize,
       "cgprsCgPathRequest": cgprsCgPathRequest,
       "cgprsCgContainerVolThresh": cgprsCgContainerVolThresh,
       "cgprsCgMapDataTos": cgprsCgMapDataTos,
       "cgprsCgPathProtocol": cgprsCgPathProtocol,
       "cgprsCgServerSwitchTimeout": cgprsCgServerSwitchTimeout,
       "cgprsCgConditionLimit": cgprsCgConditionLimit,
       "cgprsCgGtpPrimePort": cgprsCgGtpPrimePort,
       "cgprsCgN3BufferSize": cgprsCgN3BufferSize,
       "cgprsCgChargeForRoamersOnly": cgprsCgChargeForRoamersOnly,
       "cgprsCgTariffTimeMaxEntries": cgprsCgTariffTimeMaxEntries,
       "cgprsCgTariffTimeNextIndex": cgprsCgTariffTimeNextIndex,
       "cgprsCgTariffTimeTable": cgprsCgTariffTimeTable,
       "cgprsCgTariffTimeEntry": cgprsCgTariffTimeEntry,
       "cgprsCgTariffTimeIndex": cgprsCgTariffTimeIndex,
       "cgprsCgTariffTimeRowStatus": cgprsCgTariffTimeRowStatus,
       "cgprsCgTariffTimeHour": cgprsCgTariffTimeHour,
       "cgprsCgTariffTimeMin": cgprsCgTariffTimeMin,
       "cgprsCgTariffTimeSec": cgprsCgTariffTimeSec,
       "cgprsCgGatewayTable": cgprsCgGatewayTable,
       "cgprsCgGatewayEntry": cgprsCgGatewayEntry,
       "cgprsCgGatewayIndex": cgprsCgGatewayIndex,
       "cgprsCgGatewayAddrType": cgprsCgGatewayAddrType,
       "cgprsCgGatewayAddr": cgprsCgGatewayAddr,
       "cgprsCgGatewayRowStatus": cgprsCgGatewayRowStatus,
       "cgprsCgOperStatus": cgprsCgOperStatus,
       "cgprsCgLinkState": cgprsCgLinkState,
       "cgprsCgClearCdrPartialCdr": cgprsCgClearCdrPartialCdr,
       "cgprsCgSgsnChangeLimit": cgprsCgSgsnChangeLimit,
       "cgprsCgCdrSgsnChangeLimit": cgprsCgCdrSgsnChangeLimit,
       "cgprsCgRelease": cgprsCgRelease,
       "cgprsCgGtpShortHeaderEnable": cgprsCgGtpShortHeaderEnable,
       "cgprsCgTransFormNumRespEnable": cgprsCgTransFormNumRespEnable,
       "cgprsCgContainerTimeLimit": cgprsCgContainerTimeLimit,
       "cgprsCgProfileTable": cgprsCgProfileTable,
       "cgprsCgProfileEntry": cgprsCgProfileEntry,
       "cgprsCgProfileNum": cgprsCgProfileNum,
       "cgprsCgProfileRowStatus": cgprsCgProfileRowStatus,
       "cgprsCgProfileDesc": cgprsCgProfileDesc,
       "cgprsCgProfileCategory": cgprsCgProfileCategory,
       "cgprsCgProfileCdrSuppress": cgprsCgProfileCdrSuppress,
       "cgprsCgProfileVolumeLimit": cgprsCgProfileVolumeLimit,
       "cgprsCgProfileVolumeLimitReset": cgprsCgProfileVolumeLimitReset,
       "cgprsCgProfileDurLimit": cgprsCgProfileDurLimit,
       "cgprsCgProfileDurLimitReset": cgprsCgProfileDurLimitReset,
       "cgprsCgProfileTariffTime": cgprsCgProfileTariffTime,
       "cgprsCgProfileSgsnChange": cgprsCgProfileSgsnChange,
       "cgprsCgProfileCdrSuppressPrepaid": cgprsCgProfileCdrSuppressPrepaid,
       "cgprsCgProfileContentDccaProfile": cgprsCgProfileContentDccaProfile,
       "cgprsCgProfileContentPostTime": cgprsCgProfileContentPostTime,
       "cgprsCgProfileContentPostValTime": cgprsCgProfileContentPostValTime,
       "cgprsCgProfileContentPostVolume": cgprsCgProfileContentPostVolume,
       "cgprsCgProfileContentRulebaseId": cgprsCgProfileContentRulebaseId,
       "cgprsCgProfileContentPostQosChange": cgprsCgProfileContentPostQosChange,
       "cgprsCgProfileContentPostSgsnChange": cgprsCgProfileContentPostSgsnChange,
       "cgprsCgProfileContentPostRatChange": cgprsCgProfileContentPostRatChange,
       "cgprsCgProfileContentPostPlmnChange": cgprsCgProfileContentPostPlmnChange,
       "cgprsCgProfileStorageType": cgprsCgProfileStorageType,
       "cgprsCgProfileContentPostValidityTime": cgprsCgProfileContentPostValidityTime,
       "cgprsCgProfileContentPostUserLocChange": cgprsCgProfileContentPostUserLocChange,
       "cgprsCgProfileScdrEnable": cgprsCgProfileScdrEnable,
       "cgprsCgProfileMapTable": cgprsCgProfileMapTable,
       "cgprsCgProfileMapEntry": cgprsCgProfileMapEntry,
       "cgprsCgProfileMapCategory": cgprsCgProfileMapCategory,
       "cgprsCgProfileMapNum": cgprsCgProfileMapNum,
       "cgprsCgProfileMapOverride": cgprsCgProfileMapOverride,
       "cgprsCgProfileMapTrusted": cgprsCgProfileMapTrusted,
       "cgprsCgProfileMapNumber": cgprsCgProfileMapNumber,
       "cgprsCgChargingCharReject": cgprsCgChargingCharReject,
       "cgprsCgServiceMode": cgprsCgServiceMode,
       "cgprsCgPartialCdrGenEnable": cgprsCgPartialCdrGenEnable,
       "cgprsCgSwitchOverPriority": cgprsCgSwitchOverPriority,
       "cgprsCgCharSelectionMode": cgprsCgCharSelectionMode,
       "cgprsCgReconnect": cgprsCgReconnect,
       "cgprsCgPtcEnable": cgprsCgPtcEnable,
       "cgprsCgPtcPossiblyDupEnable": cgprsCgPtcPossiblyDupEnable,
       "cgprsCgCdrOptionServiceRecord": cgprsCgCdrOptionServiceRecord,
       "cgprsCgPartialCdrGenEnableAll": cgprsCgPartialCdrGenEnableAll,
       "cgprsCgCdrOptionApn": cgprsCgCdrOptionApn,
       "cgprsCgCdrOptionVirtualApn": cgprsCgCdrOptionVirtualApn,
       "cgprsCgCdrOptionApnSelMode": cgprsCgCdrOptionApnSelMode,
       "cgprsCgCdrOptionDynamicAddr": cgprsCgCdrOptionDynamicAddr,
       "cgprsCgCdrOptionNip": cgprsCgCdrOptionNip,
       "cgprsCgCdrOptionPdpAddress": cgprsCgCdrOptionPdpAddress,
       "cgprsCgCdrOptionPdpType": cgprsCgCdrOptionPdpType,
       "cgprsCgCdrOptionSerMsisdn": cgprsCgCdrOptionSerMsisdn,
       "cgprsCgCdrOptionSgsnPlmn": cgprsCgCdrOptionSgsnPlmn,
       "cgprsCgCdrOptionCamelCharInfo": cgprsCgCdrOptionCamelCharInfo,
       "cgprsCgCdrOptionImeisv": cgprsCgCdrOptionImeisv,
       "cgprsCgCdrOptionMsTimeZone": cgprsCgCdrOptionMsTimeZone,
       "cgprsCgCdrOptionRatType": cgprsCgCdrOptionRatType,
       "cgprsCgCdrOptionUserLocInfo": cgprsCgCdrOptionUserLocInfo,
       "cgprsCgServiceRecordIncludeRat": cgprsCgServiceRecordIncludeRat,
       "cgprsCgServiceRecordIncludePlmn": cgprsCgServiceRecordIncludePlmn,
       "cgprsCgChargingSrcInterface": cgprsCgChargingSrcInterface,
       "cgprsCgServiceRecordIncludeUserLocInfo": cgprsCgServiceRecordIncludeUserLocInfo,
       "cgprsCgGroupTable": cgprsCgGroupTable,
       "cgprsCgGroupEntry": cgprsCgGroupEntry,
       "cgprsCgGroupIndex": cgprsCgGroupIndex,
       "cgprsCgGroupIscsi": cgprsCgGroupIscsi,
       "cgprsCgGroupServiceMode": cgprsCgGroupServiceMode,
       "cgprsCgGroupSwitchOverPriority": cgprsCgGroupSwitchOverPriority,
       "cgprsCgGroupRowStatus": cgprsCgGroupRowStatus,
       "cgprsCgGatewayIpTable": cgprsCgGatewayIpTable,
       "cgprsCgGatewayIpEntry": cgprsCgGatewayIpEntry,
       "cgprsCgGatewayIpIndex": cgprsCgGatewayIpIndex,
       "cgprsCgGatewayIpAddrType": cgprsCgGatewayIpAddrType,
       "cgprsCgGatewayIpAddr": cgprsCgGatewayIpAddr,
       "cgprsCgGatewayOperStatus": cgprsCgGatewayOperStatus,
       "cgprsCgGatewayLinkState": cgprsCgGatewayLinkState,
       "cgprsCgGateway": cgprsCgGateway,
       "cgprsCgGatewayIpRowStatus": cgprsCgGatewayIpRowStatus,
       "cgprsCgProfileContentDccaProfileTable": cgprsCgProfileContentDccaProfileTable,
       "cgprsCgProfileContentDccaProfileEntry": cgprsCgProfileContentDccaProfileEntry,
       "cgprsCgProfileContentDccaProfileName": cgprsCgProfileContentDccaProfileName,
       "cgprsCgProfileContentDccaProfileRowStatus": cgprsCgProfileContentDccaProfileRowStatus,
       "cgprsCgProfileContentDccaProfileWeight": cgprsCgProfileContentDccaProfileWeight,
       "cgprsCgScdrEnable": cgprsCgScdrEnable,
       "ciscoGprsChargingOthers": ciscoGprsChargingOthers,
       "ciscoGprsChargingStats": ciscoGprsChargingStats,
       "cgprsCgDownTimes": cgprsCgDownTimes,
       "cgprsCgAccPtNum": cgprsCgAccPtNum,
       "cgprsCgCdrOpenedNum": cgprsCgCdrOpenedNum,
       "cgprsCgCdrClosedNum": cgprsCgCdrClosedNum,
       "cgprsCgContainerNum": cgprsCgContainerNum,
       "cgprsCgPendingMsgNum": cgprsCgPendingMsgNum,
       "cgprsCgSentMsgNum": cgprsCgSentMsgNum,
       "cgprsCgTotalCdrOpened": cgprsCgTotalCdrOpened,
       "cgprsCgTotalContainerCreated": cgprsCgTotalContainerCreated,
       "cgprsCgTotalServiceRecords": cgprsCgTotalServiceRecords,
       "cgprsCgGatewayGroupStatisticsTable": cgprsCgGatewayGroupStatisticsTable,
       "cgprsCgGatewayGroupStatisticsEntry": cgprsCgGatewayGroupStatisticsEntry,
       "cgprsCgGatewayGroupCgDownTimes": cgprsCgGatewayGroupCgDownTimes,
       "cgprsCgGatewayGroupAccPtNum": cgprsCgGatewayGroupAccPtNum,
       "cgprsCgGatewayGroupCdrOpenedNum": cgprsCgGatewayGroupCdrOpenedNum,
       "cgprsCgGatewayGroupCdrClosedNum": cgprsCgGatewayGroupCdrClosedNum,
       "cgprsCgGatewayGroupContainerNum": cgprsCgGatewayGroupContainerNum,
       "cgprsCgGatewayGroupServiceRecordsNum": cgprsCgGatewayGroupServiceRecordsNum,
       "cgprsCgGatewayGroupPendingMsgNum": cgprsCgGatewayGroupPendingMsgNum,
       "cgprsCgGatewayGroupCdrPendingMsgIscsiNum": cgprsCgGatewayGroupCdrPendingMsgIscsiNum,
       "cgprsCgGatewayGroupCdrPendingMsgCgPathNum": cgprsCgGatewayGroupCdrPendingMsgCgPathNum,
       "cgprsCgGatewayGroupCdrPendingMsgMaintNum": cgprsCgGatewayGroupCdrPendingMsgMaintNum,
       "cgprsCgGatewayGroupTotalCdrOpened": cgprsCgGatewayGroupTotalCdrOpened,
       "cgprsCgGatewayGroupTotalContainerCreated": cgprsCgGatewayGroupTotalContainerCreated,
       "cgprsCgGatewayGroupTotalServiceRecords": cgprsCgGatewayGroupTotalServiceRecords,
       "cgprsCgGatewayGroupTotalSentMsg": cgprsCgGatewayGroupTotalSentMsg,
       "cgprsCgGatewayGroupTotalSentMsgToIscsi": cgprsCgGatewayGroupTotalSentMsgToIscsi,
       "cgprsCgGatewayGroupTotalSentMsgToCg": cgprsCgGatewayGroupTotalSentMsgToCg,
       "ciscoGprsChargingAlarms": ciscoGprsChargingAlarms,
       "cgprsCgAlarmEnable": cgprsCgAlarmEnable,
       "cgprsCgAlarmHistTableMax": cgprsCgAlarmHistTableMax,
       "cgprsCgAlarmHistTable": cgprsCgAlarmHistTable,
       "cgprsCgAlarmHistEntry": cgprsCgAlarmHistEntry,
       "cgprsCgAlarmHistIndex": cgprsCgAlarmHistIndex,
       "cgprsCgAlarmHistType": cgprsCgAlarmHistType,
       "cgprsCgAlarmHistAddrType": cgprsCgAlarmHistAddrType,
       "cgprsCgAlarmHistAddress": cgprsCgAlarmHistAddress,
       "cgprsCgAlarmHistSeverity": cgprsCgAlarmHistSeverity,
       "cgprsCgAlarmHistInfo": cgprsCgAlarmHistInfo,
       "cgprsCgAlarmHistLatestIndex": cgprsCgAlarmHistLatestIndex,
       "cgprsCgGatewayGroupAlarmHistTable": cgprsCgGatewayGroupAlarmHistTable,
       "cgprsCgGatewayGroupAlarmHistEntry": cgprsCgGatewayGroupAlarmHistEntry,
       "cgprsCgGatewayGroupAlarmHistIndex": cgprsCgGatewayGroupAlarmHistIndex,
       "cgprsCgGatewayGroupAlarmHistType": cgprsCgGatewayGroupAlarmHistType,
       "cgprsCgGatewayGroupAlarmHistAddrType": cgprsCgGatewayGroupAlarmHistAddrType,
       "cgprsCgGatewayGroupAlarmHistAddress": cgprsCgGatewayGroupAlarmHistAddress,
       "cgprsCgGatewayGroupAlarmHistSeverity": cgprsCgGatewayGroupAlarmHistSeverity,
       "cgprsCgGatewayGroupAlarmHistInfo": cgprsCgGatewayGroupAlarmHistInfo,
       "cgprsCgGatewayGroupAlarmEnable": cgprsCgGatewayGroupAlarmEnable,
       "ciscoGprsChargingStatus": ciscoGprsChargingStatus,
       "cgprsCgActiveChgGatewayAddrType": cgprsCgActiveChgGatewayAddrType,
       "cgprsCgActiveChgGatewayAddress": cgprsCgActiveChgGatewayAddress,
       "cgprsCgOldChgGatewayAddress": cgprsCgOldChgGatewayAddress,
       "cgprsCgGatewayGroupStatusTable": cgprsCgGatewayGroupStatusTable,
       "cgprsCgGatewayGroupStatusEntry": cgprsCgGatewayGroupStatusEntry,
       "cgprsCgGatewayGroupStatusAddrType": cgprsCgGatewayGroupStatusAddrType,
       "cgprsCgGatewayGroupStatusActiveCgAddr": cgprsCgGatewayGroupStatusActiveCgAddr,
       "cgprsCgGatewayGroupStatusOldCgAddr": cgprsCgGatewayGroupStatusOldCgAddr,
       "ciscoGprsCharNotifPrefix": ciscoGprsCharNotifPrefix,
       "ciscoGprsCharNotifs": ciscoGprsCharNotifs,
       "cgprsCgAlarmNotif": cgprsCgAlarmNotif,
       "cgprsCgGatewaySwitchoverNotif": cgprsCgGatewaySwitchoverNotif,
       "cgprsCgInServiceModeNotif": cgprsCgInServiceModeNotif,
       "cgprsCgMaintenanceModeNotif": cgprsCgMaintenanceModeNotif,
       "cgprsCgGatewayGroupAlarmNotif": cgprsCgGatewayGroupAlarmNotif,
       "cgprsCgGatewayGroupSwitchoverNotif": cgprsCgGatewayGroupSwitchoverNotif,
       "cgprsCgGatewayGroupInServiceModeNotif": cgprsCgGatewayGroupInServiceModeNotif,
       "cgprsCgGatewayGroupMaintenanceModeNotif": cgprsCgGatewayGroupMaintenanceModeNotif,
       "ciscoGprsCharMIBConformances": ciscoGprsCharMIBConformances,
       "cgprsCgMIBCompliances": cgprsCgMIBCompliances,
       "cgprsCgCompliance": cgprsCgCompliance,
       "cgprsCgComplianceRev1": cgprsCgComplianceRev1,
       "cgprsCgComplianceRev2": cgprsCgComplianceRev2,
       "cgprsCgComplianceRev3": cgprsCgComplianceRev3,
       "cgprsCgComplianceRev4": cgprsCgComplianceRev4,
       "cgprsCgComplianceRev5": cgprsCgComplianceRev5,
       "cgprsCgComplianceRev6": cgprsCgComplianceRev6,
       "cgprsCgComplianceRev7": cgprsCgComplianceRev7,
       "cgprsCgComplianceRev8": cgprsCgComplianceRev8,
       "cgprsCgComplianceRev9": cgprsCgComplianceRev9,
       "cgprsCgComplianceRev10": cgprsCgComplianceRev10,
       "cgprsCgComplianceRev11": cgprsCgComplianceRev11,
       "cgprsCgComplianceRev12": cgprsCgComplianceRev12,
       "cgprsCgMIBGroups": cgprsCgMIBGroups,
       "cgprsCgMIBConfigGroup": cgprsCgMIBConfigGroup,
       "cgprsCgMIBStatsGroup": cgprsCgMIBStatsGroup,
       "cgprsCgMIBAlarmsGroup": cgprsCgMIBAlarmsGroup,
       "cgprsCgMIBNotifGroup": cgprsCgMIBNotifGroup,
       "cgprsCgMIBConfigGroupRev1": cgprsCgMIBConfigGroupRev1,
       "cgprsCgMIBStatsGroupRev1": cgprsCgMIBStatsGroupRev1,
       "cgprsCgMIBConfigGroupRev2": cgprsCgMIBConfigGroupRev2,
       "cgprsCgMIBAlarmsGroupRev1": cgprsCgMIBAlarmsGroupRev1,
       "cgprsCgMIBConfigGroupRev3": cgprsCgMIBConfigGroupRev3,
       "cgprsCgMIBNotifGroupRev1": cgprsCgMIBNotifGroupRev1,
       "cgprsCgMIBStatsGroupRev2": cgprsCgMIBStatsGroupRev2,
       "cgprsCgMIBStatusGroup": cgprsCgMIBStatusGroup,
       "cgprsCgMIBConfigGroupR60": cgprsCgMIBConfigGroupR60,
       "cgprsCgMIBStatusGroupR60": cgprsCgMIBStatusGroupR60,
       "cgprsCgMIBConfigProfileChangeGroup": cgprsCgMIBConfigProfileChangeGroup,
       "cgprsCgMIBConfigGroupRev4": cgprsCgMIBConfigGroupRev4,
       "cgprsCgMIBExtConfigGroup": cgprsCgMIBExtConfigGroup,
       "cgprsCgMIBConfigGroupR80": cgprsCgMIBConfigGroupR80,
       "cgprsCgMIBConfigProfileChangeGroupRev1": cgprsCgMIBConfigProfileChangeGroupRev1,
       "cgprsCgMIBConfigGroupR90": cgprsCgMIBConfigGroupR90,
       "cgprsCgMIBStatsGroupRev3": cgprsCgMIBStatsGroupRev3,
       "cgprsCgMIBAlarmsGroupRev2": cgprsCgMIBAlarmsGroupRev2,
       "cgprsCgMIBStatusGroupRev1": cgprsCgMIBStatusGroupRev1,
       "cgprsCgMIBConfigGroupRev5": cgprsCgMIBConfigGroupRev5,
       "cgprsCgMIBNotifGroupRev2": cgprsCgMIBNotifGroupRev2,
       "cgprsCgMIBConfigGroupR100": cgprsCgMIBConfigGroupR100,
       "cgprsCgMIBConfigGroupR100Rev1": cgprsCgMIBConfigGroupR100Rev1,
       "cgprsCgMIBConfigProfileChangeGroupRev1Sup1": cgprsCgMIBConfigProfileChangeGroupRev1Sup1}
)
