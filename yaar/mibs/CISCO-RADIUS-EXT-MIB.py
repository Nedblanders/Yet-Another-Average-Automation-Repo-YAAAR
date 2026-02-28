# SNMP MIB module (CISCO-RADIUS-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-RADIUS-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:59:41 2026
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

(InetPortNumber,) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetPortNumber")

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
 TimeInterval) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeInterval")


# MODULE-IDENTITY

ciscoRadiusExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 736)
)
if mibBuilder.loadTexts:
    ciscoRadiusExtMIB.setRevisions(
        ("2020-09-08 00:00",
         "2010-05-25 00:00",
         "2010-05-20 00:00")
    )
if mibBuilder.loadTexts:
    ciscoRadiusExtMIB.setLastUpdated("202009080000Z")
if mibBuilder.loadTexts:
    ciscoRadiusExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoRadiusExtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-aaa@cisco.com")
if mibBuilder.loadTexts:
    ciscoRadiusExtMIB.setDescription("This MIB module defines objects describing RADIUS (Remote Access Dialin User Service), serving as an extension of the following MIB modules: - - RADIUS-AUTH-CLIENT-MIB [RFC4668] - RADIUS-AUTH-SERVER-MIB [RFC4669] - RADIUS-ACC-CLIENT-MIB [RFC4670] - RADIUS-ACC-SERVER-MIB [RFC4671] - RADIUS-DYNAUTH-CLIENT-MIB [RFC4672] - RADIUS-DYNAUTH-SERVER-MIB [RFC4673] - [RFC4668] D. Nelson, RADIUS Authentication Client MIB for IPv6, RFC-4668, August 2006. - [RFC4669] D. Nelson, RADIUS Authentication Server MIB for IPv6, RFC-4669, August 2006. - [RFC4670] D. Nelson, RADIUS Accounting Client MIB for IPv6, RFC-4670, August 2006. - [RFC4671] D. Nelson, RADIUS Accounting Server MIB for IPv6, RFC-4671, August 2006. - [RFC4672] S. De Cnodder, N. Jonnala, M. Chiba, RADIUS Dynamic Authorization Client MIB, RFC-4672, September 2006. - [RFC4673] S. De Cnodder, N. Jonnala, M. Chiba, RADIUS Dynamic Authorization Server MIB, RFC-4673, September 2006.")


# Types definitions


# TEXTUAL-CONVENTIONS



class RadiusSourceIdentifier(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention represents the range of identifers used when 'extended RADIUS source port' is configured."


# MIB Managed Objects in the order of their OIDs

_CRadiusExtMIBObjects_ObjectIdentity = ObjectIdentity
cRadiusExtMIBObjects = _CRadiusExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1)
)
_CreClientGlobal_ObjectIdentity = ObjectIdentity
creClientGlobal = _CreClientGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 1)
)
_CreClientTotalMaxInQLength_Type = Gauge32
_CreClientTotalMaxInQLength_Object = MibScalar
creClientTotalMaxInQLength = _CreClientTotalMaxInQLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 1, 1),
    _CreClientTotalMaxInQLength_Type()
)
creClientTotalMaxInQLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creClientTotalMaxInQLength.setStatus("current")
if mibBuilder.loadTexts:
    creClientTotalMaxInQLength.setUnits("RADIUS packets")
if mibBuilder.loadTexts:
    creClientTotalMaxInQLength.setDescription("This object indicates the maximum length of the queue which stores the incoming RADIUS packets.")
_CreClientTotalMaxWaitQLength_Type = Gauge32
_CreClientTotalMaxWaitQLength_Object = MibScalar
creClientTotalMaxWaitQLength = _CreClientTotalMaxWaitQLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 1, 2),
    _CreClientTotalMaxWaitQLength_Type()
)
creClientTotalMaxWaitQLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creClientTotalMaxWaitQLength.setStatus("current")
if mibBuilder.loadTexts:
    creClientTotalMaxWaitQLength.setUnits("RADIUS packets")
if mibBuilder.loadTexts:
    creClientTotalMaxWaitQLength.setDescription("This object indicates the maximum length of the queue which stores the pending RADIUS packets for which the responses are outstanding.")
_CreClientTotalMaxDoneQLength_Type = Gauge32
_CreClientTotalMaxDoneQLength_Object = MibScalar
creClientTotalMaxDoneQLength = _CreClientTotalMaxDoneQLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 1, 3),
    _CreClientTotalMaxDoneQLength_Type()
)
creClientTotalMaxDoneQLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creClientTotalMaxDoneQLength.setStatus("current")
if mibBuilder.loadTexts:
    creClientTotalMaxDoneQLength.setUnits("RADIUS packets")
if mibBuilder.loadTexts:
    creClientTotalMaxDoneQLength.setDescription("This object indicates the maximum length of the queue which stores those RADIUS packets for which the responses are received.")
_CreClientTotalAccessRejects_Type = Counter32
_CreClientTotalAccessRejects_Object = MibScalar
creClientTotalAccessRejects = _CreClientTotalAccessRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 1, 4),
    _CreClientTotalAccessRejects_Type()
)
creClientTotalAccessRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creClientTotalAccessRejects.setStatus("current")
if mibBuilder.loadTexts:
    creClientTotalAccessRejects.setUnits("RADIUS packets")
if mibBuilder.loadTexts:
    creClientTotalAccessRejects.setDescription("This object indicates the number of access reject packets received by the RADIUS client.")
_CreClientTotalAverageResponseDelay_Type = TimeInterval
_CreClientTotalAverageResponseDelay_Object = MibScalar
creClientTotalAverageResponseDelay = _CreClientTotalAverageResponseDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 1, 5),
    _CreClientTotalAverageResponseDelay_Type()
)
creClientTotalAverageResponseDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creClientTotalAverageResponseDelay.setStatus("current")
if mibBuilder.loadTexts:
    creClientTotalAverageResponseDelay.setDescription("This object indicates the overall response delay experienced by RADIUS packets (both authentication and accounting).")
_CreClientSourcePortRangeStart_Type = InetPortNumber
_CreClientSourcePortRangeStart_Object = MibScalar
creClientSourcePortRangeStart = _CreClientSourcePortRangeStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 1, 6),
    _CreClientSourcePortRangeStart_Type()
)
creClientSourcePortRangeStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creClientSourcePortRangeStart.setStatus("current")
if mibBuilder.loadTexts:
    creClientSourcePortRangeStart.setDescription("If the 'extended RADIUS source ports' is configured, multiple source ports are used for sending out RADIUS authentication or accounting requests. This MIB object indicates the port value from where this range starts.")
_CreClientSourcePortRangeEnd_Type = InetPortNumber
_CreClientSourcePortRangeEnd_Object = MibScalar
creClientSourcePortRangeEnd = _CreClientSourcePortRangeEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 1, 7),
    _CreClientSourcePortRangeEnd_Type()
)
creClientSourcePortRangeEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creClientSourcePortRangeEnd.setStatus("current")
if mibBuilder.loadTexts:
    creClientSourcePortRangeEnd.setDescription("If the 'extended RADIUS source port' is configured, multiple source ports are used for sending out RADIUS authentication or accounting requests. This MIB object indicates the port value where this range ends.")
_CreClientLastUsedSourcePort_Type = InetPortNumber
_CreClientLastUsedSourcePort_Object = MibScalar
creClientLastUsedSourcePort = _CreClientLastUsedSourcePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 1, 8),
    _CreClientLastUsedSourcePort_Type()
)
creClientLastUsedSourcePort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creClientLastUsedSourcePort.setStatus("current")
if mibBuilder.loadTexts:
    creClientLastUsedSourcePort.setDescription("If the 'extended RADIUS source ports' is configured, multiple source ports are used for sending out RADIUS authentication or accounting requests. This MIB object indicates the last source port that was used to send out a RADIUS authentication or accounting request.")
_CreClientLastUsedSourceId_Type = RadiusSourceIdentifier
_CreClientLastUsedSourceId_Object = MibScalar
creClientLastUsedSourceId = _CreClientLastUsedSourceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 1, 9),
    _CreClientLastUsedSourceId_Type()
)
creClientLastUsedSourceId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creClientLastUsedSourceId.setStatus("current")
if mibBuilder.loadTexts:
    creClientLastUsedSourceId.setDescription("This MIB object indicates the last source identifier that was used to send out a RADIUS packet when 'extended RADIUS source ports' is configured. The source identifier is a counter that is incremented everytime a RADIUS authentication or an accounting packet is sent.")
_CreClientTotalAccessAccepts_Type = Counter32
_CreClientTotalAccessAccepts_Object = MibScalar
creClientTotalAccessAccepts = _CreClientTotalAccessAccepts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 1, 10),
    _CreClientTotalAccessAccepts_Type()
)
creClientTotalAccessAccepts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creClientTotalAccessAccepts.setStatus("current")
if mibBuilder.loadTexts:
    creClientTotalAccessAccepts.setUnits("RADIUS packets")
if mibBuilder.loadTexts:
    creClientTotalAccessAccepts.setDescription("This object indicates the number of access accept packets\\n\\ received by the RADIUS client.")
_CreClientAuthentication_ObjectIdentity = ObjectIdentity
creClientAuthentication = _CreClientAuthentication_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 2)
)
_CreAuthClientBadAuthenticators_Type = Counter32
_CreAuthClientBadAuthenticators_Object = MibScalar
creAuthClientBadAuthenticators = _CreAuthClientBadAuthenticators_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 2, 1),
    _CreAuthClientBadAuthenticators_Type()
)
creAuthClientBadAuthenticators.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAuthClientBadAuthenticators.setStatus("current")
if mibBuilder.loadTexts:
    creAuthClientBadAuthenticators.setUnits("RADIUS packets")
if mibBuilder.loadTexts:
    creAuthClientBadAuthenticators.setDescription("This object indicates the number of RADIUS authentication response packets received which contained invalid authenticators.")
_CreAuthClientUnknownResponses_Type = Counter32
_CreAuthClientUnknownResponses_Object = MibScalar
creAuthClientUnknownResponses = _CreAuthClientUnknownResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 2, 2),
    _CreAuthClientUnknownResponses_Type()
)
creAuthClientUnknownResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAuthClientUnknownResponses.setStatus("current")
if mibBuilder.loadTexts:
    creAuthClientUnknownResponses.setUnits("RADIUS packets")
if mibBuilder.loadTexts:
    creAuthClientUnknownResponses.setDescription("This object indicates the number of unknown RADIUS authentication responses received.")
_CreAuthClientTotalPacketsWithResponses_Type = Counter32
_CreAuthClientTotalPacketsWithResponses_Object = MibScalar
creAuthClientTotalPacketsWithResponses = _CreAuthClientTotalPacketsWithResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 2, 3),
    _CreAuthClientTotalPacketsWithResponses_Type()
)
creAuthClientTotalPacketsWithResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAuthClientTotalPacketsWithResponses.setStatus("current")
if mibBuilder.loadTexts:
    creAuthClientTotalPacketsWithResponses.setUnits("RADIUS packets")
if mibBuilder.loadTexts:
    creAuthClientTotalPacketsWithResponses.setDescription("This object indicates the number of RADIUS authentication packets that received responses.")
_CreAuthClientBufferAllocFailures_Type = Counter32
_CreAuthClientBufferAllocFailures_Object = MibScalar
creAuthClientBufferAllocFailures = _CreAuthClientBufferAllocFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 2, 4),
    _CreAuthClientBufferAllocFailures_Type()
)
creAuthClientBufferAllocFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAuthClientBufferAllocFailures.setStatus("current")
if mibBuilder.loadTexts:
    creAuthClientBufferAllocFailures.setUnits("buffer failures")
if mibBuilder.loadTexts:
    creAuthClientBufferAllocFailures.setDescription("This object indicates the number of buffer allocation failures encountered during RADIUS request formation.")
_CreAuthClientTotalResponses_Type = Counter32
_CreAuthClientTotalResponses_Object = MibScalar
creAuthClientTotalResponses = _CreAuthClientTotalResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 2, 5),
    _CreAuthClientTotalResponses_Type()
)
creAuthClientTotalResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAuthClientTotalResponses.setStatus("current")
if mibBuilder.loadTexts:
    creAuthClientTotalResponses.setUnits("RADIUS packets")
if mibBuilder.loadTexts:
    creAuthClientTotalResponses.setDescription("This object indicates the number of RADIUS authentication response packets received by the RADIUS client.")
_CreAuthClientTotalPacketsWithoutResponses_Type = Counter32
_CreAuthClientTotalPacketsWithoutResponses_Object = MibScalar
creAuthClientTotalPacketsWithoutResponses = _CreAuthClientTotalPacketsWithoutResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 2, 6),
    _CreAuthClientTotalPacketsWithoutResponses_Type()
)
creAuthClientTotalPacketsWithoutResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAuthClientTotalPacketsWithoutResponses.setStatus("current")
if mibBuilder.loadTexts:
    creAuthClientTotalPacketsWithoutResponses.setUnits("RADIUS packets")
if mibBuilder.loadTexts:
    creAuthClientTotalPacketsWithoutResponses.setDescription("This object indicates the number of RADIUS authentication packets that never received a response.")
_CreAuthClientAverageResponseDelay_Type = TimeInterval
_CreAuthClientAverageResponseDelay_Object = MibScalar
creAuthClientAverageResponseDelay = _CreAuthClientAverageResponseDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 2, 7),
    _CreAuthClientAverageResponseDelay_Type()
)
creAuthClientAverageResponseDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAuthClientAverageResponseDelay.setStatus("current")
if mibBuilder.loadTexts:
    creAuthClientAverageResponseDelay.setDescription("This object indicates the average response delay experienced for RADIUS authentication requests.")
_CreAuthClientMaxResponseDelay_Type = TimeInterval
_CreAuthClientMaxResponseDelay_Object = MibScalar
creAuthClientMaxResponseDelay = _CreAuthClientMaxResponseDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 2, 8),
    _CreAuthClientMaxResponseDelay_Type()
)
creAuthClientMaxResponseDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAuthClientMaxResponseDelay.setStatus("current")
if mibBuilder.loadTexts:
    creAuthClientMaxResponseDelay.setDescription("This object indicates the maximum delay experienced for RADIUS authentication requests.")


class _CreAuthClientMaxBufferSize_Type(Unsigned32):
    """Custom type creAuthClientMaxBufferSize based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CreAuthClientMaxBufferSize_Type.__name__ = "Unsigned32"
_CreAuthClientMaxBufferSize_Object = MibScalar
creAuthClientMaxBufferSize = _CreAuthClientMaxBufferSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 2, 9),
    _CreAuthClientMaxBufferSize_Type()
)
creAuthClientMaxBufferSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAuthClientMaxBufferSize.setStatus("current")
if mibBuilder.loadTexts:
    creAuthClientMaxBufferSize.setUnits("bytes")
if mibBuilder.loadTexts:
    creAuthClientMaxBufferSize.setDescription("This object indicates the maximum buffer size for RADIUS authentication packet.")
_CreAuthClientTimeouts_Type = Counter32
_CreAuthClientTimeouts_Object = MibScalar
creAuthClientTimeouts = _CreAuthClientTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 2, 10),
    _CreAuthClientTimeouts_Type()
)
creAuthClientTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAuthClientTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    creAuthClientTimeouts.setUnits("timeouts")
if mibBuilder.loadTexts:
    creAuthClientTimeouts.setDescription("This object indicates the number of timeouts that have occurred for RADIUS authentication. After a timeout the client may retry sending the request to the same server or to a different server or give up depending on the configuration.")
_CreAuthClientDupIDs_Type = Counter32
_CreAuthClientDupIDs_Object = MibScalar
creAuthClientDupIDs = _CreAuthClientDupIDs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 2, 11),
    _CreAuthClientDupIDs_Type()
)
creAuthClientDupIDs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAuthClientDupIDs.setStatus("current")
if mibBuilder.loadTexts:
    creAuthClientDupIDs.setUnits("RADIUS packets")
if mibBuilder.loadTexts:
    creAuthClientDupIDs.setDescription("This object indicates the number of times client has received duplicate authentication responses with the same identifier. Out of these two packets, the later packet is considered as a true match.")
_CreAuthClientMalformedResponses_Type = Counter32
_CreAuthClientMalformedResponses_Object = MibScalar
creAuthClientMalformedResponses = _CreAuthClientMalformedResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 2, 12),
    _CreAuthClientMalformedResponses_Type()
)
creAuthClientMalformedResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAuthClientMalformedResponses.setStatus("current")
if mibBuilder.loadTexts:
    creAuthClientMalformedResponses.setUnits("RADIUS packets")
if mibBuilder.loadTexts:
    creAuthClientMalformedResponses.setDescription("This object indicates the number of malformed RADIUS authentication responses received. Malformed packets include packets with an invalid length.")
_CreAuthClientLastUsedSourceId_Type = RadiusSourceIdentifier
_CreAuthClientLastUsedSourceId_Object = MibScalar
creAuthClientLastUsedSourceId = _CreAuthClientLastUsedSourceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 2, 13),
    _CreAuthClientLastUsedSourceId_Type()
)
creAuthClientLastUsedSourceId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAuthClientLastUsedSourceId.setStatus("current")
if mibBuilder.loadTexts:
    creAuthClientLastUsedSourceId.setDescription("This MIB object indicates the last source identifier that was used to send out a RADIUS authentication request when 'extended RADIUS source ports' is configured. The source identifier is a counter that is incremented everytime a RADIUS authentication request is sent.")
_CreClientAccounting_ObjectIdentity = ObjectIdentity
creClientAccounting = _CreClientAccounting_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 3)
)
_CreAcctClientBadAuthenticators_Type = Counter32
_CreAcctClientBadAuthenticators_Object = MibScalar
creAcctClientBadAuthenticators = _CreAcctClientBadAuthenticators_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 3, 1),
    _CreAcctClientBadAuthenticators_Type()
)
creAcctClientBadAuthenticators.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAcctClientBadAuthenticators.setStatus("current")
if mibBuilder.loadTexts:
    creAcctClientBadAuthenticators.setUnits("RADIUS packets")
if mibBuilder.loadTexts:
    creAcctClientBadAuthenticators.setDescription("This object indicates the number of RADIUS Accounting-Response packets received with invalid authenticators.")
_CreAcctClientUnknownResponses_Type = Counter32
_CreAcctClientUnknownResponses_Object = MibScalar
creAcctClientUnknownResponses = _CreAcctClientUnknownResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 3, 2),
    _CreAcctClientUnknownResponses_Type()
)
creAcctClientUnknownResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAcctClientUnknownResponses.setStatus("current")
if mibBuilder.loadTexts:
    creAcctClientUnknownResponses.setUnits("RADIUS packets")
if mibBuilder.loadTexts:
    creAcctClientUnknownResponses.setDescription("This object indicates the number of unknown RADIUS accounting responses received.")
_CreAcctClientTotalPacketsWithResponses_Type = Counter32
_CreAcctClientTotalPacketsWithResponses_Object = MibScalar
creAcctClientTotalPacketsWithResponses = _CreAcctClientTotalPacketsWithResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 3, 3),
    _CreAcctClientTotalPacketsWithResponses_Type()
)
creAcctClientTotalPacketsWithResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAcctClientTotalPacketsWithResponses.setStatus("current")
if mibBuilder.loadTexts:
    creAcctClientTotalPacketsWithResponses.setUnits("RADIUS packets")
if mibBuilder.loadTexts:
    creAcctClientTotalPacketsWithResponses.setDescription("This object indicates the number of RADIUS accounting packets that received responses.")
_CreAcctClientBufferAllocFailures_Type = Counter32
_CreAcctClientBufferAllocFailures_Object = MibScalar
creAcctClientBufferAllocFailures = _CreAcctClientBufferAllocFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 3, 4),
    _CreAcctClientBufferAllocFailures_Type()
)
creAcctClientBufferAllocFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAcctClientBufferAllocFailures.setStatus("current")
if mibBuilder.loadTexts:
    creAcctClientBufferAllocFailures.setUnits("buffer failures")
if mibBuilder.loadTexts:
    creAcctClientBufferAllocFailures.setDescription("This object indicates the number of buffer allocation failures encountered for RADIUS accounting request.")
_CreAcctClientTotalResponses_Type = Counter32
_CreAcctClientTotalResponses_Object = MibScalar
creAcctClientTotalResponses = _CreAcctClientTotalResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 3, 5),
    _CreAcctClientTotalResponses_Type()
)
creAcctClientTotalResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAcctClientTotalResponses.setStatus("current")
if mibBuilder.loadTexts:
    creAcctClientTotalResponses.setUnits("RADIUS packets")
if mibBuilder.loadTexts:
    creAcctClientTotalResponses.setDescription("This object indicates the number of RADIUS accounting response packets received by the RADIUS client.")
_CreAcctClientTotalPacketsWithoutResponses_Type = Counter32
_CreAcctClientTotalPacketsWithoutResponses_Object = MibScalar
creAcctClientTotalPacketsWithoutResponses = _CreAcctClientTotalPacketsWithoutResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 3, 6),
    _CreAcctClientTotalPacketsWithoutResponses_Type()
)
creAcctClientTotalPacketsWithoutResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAcctClientTotalPacketsWithoutResponses.setStatus("current")
if mibBuilder.loadTexts:
    creAcctClientTotalPacketsWithoutResponses.setUnits("RADIUS packets")
if mibBuilder.loadTexts:
    creAcctClientTotalPacketsWithoutResponses.setDescription("This object indicates the number of RADIUS accounting packets that never received a response.")
_CreAcctClientAverageResponseDelay_Type = TimeInterval
_CreAcctClientAverageResponseDelay_Object = MibScalar
creAcctClientAverageResponseDelay = _CreAcctClientAverageResponseDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 3, 7),
    _CreAcctClientAverageResponseDelay_Type()
)
creAcctClientAverageResponseDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAcctClientAverageResponseDelay.setStatus("current")
if mibBuilder.loadTexts:
    creAcctClientAverageResponseDelay.setDescription("This object indicates the average response delay experienced for RADIUS accounting.")
_CreAcctClientMaxResponseDelay_Type = TimeInterval
_CreAcctClientMaxResponseDelay_Object = MibScalar
creAcctClientMaxResponseDelay = _CreAcctClientMaxResponseDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 3, 8),
    _CreAcctClientMaxResponseDelay_Type()
)
creAcctClientMaxResponseDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAcctClientMaxResponseDelay.setStatus("current")
if mibBuilder.loadTexts:
    creAcctClientMaxResponseDelay.setDescription("This object indicates the maximum delay experienced for RADIUS accounting.")


class _CreAcctClientMaxBufferSize_Type(Unsigned32):
    """Custom type creAcctClientMaxBufferSize based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CreAcctClientMaxBufferSize_Type.__name__ = "Unsigned32"
_CreAcctClientMaxBufferSize_Object = MibScalar
creAcctClientMaxBufferSize = _CreAcctClientMaxBufferSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 3, 9),
    _CreAcctClientMaxBufferSize_Type()
)
creAcctClientMaxBufferSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAcctClientMaxBufferSize.setStatus("current")
if mibBuilder.loadTexts:
    creAcctClientMaxBufferSize.setUnits("bytes")
if mibBuilder.loadTexts:
    creAcctClientMaxBufferSize.setDescription("This object indicates the maximum buffer size for RADIUS accounting packets.")
_CreAcctClientTimeouts_Type = Counter32
_CreAcctClientTimeouts_Object = MibScalar
creAcctClientTimeouts = _CreAcctClientTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 3, 10),
    _CreAcctClientTimeouts_Type()
)
creAcctClientTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAcctClientTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    creAcctClientTimeouts.setUnits("timeouts")
if mibBuilder.loadTexts:
    creAcctClientTimeouts.setDescription("This object indicates the number of timeouts that have occurred for RADIUS accounting. After a timeout the client may retry sending the request to the same server or to a different server or give up depending on the configuration.")
_CreAcctClientDupIDs_Type = Counter32
_CreAcctClientDupIDs_Object = MibScalar
creAcctClientDupIDs = _CreAcctClientDupIDs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 3, 11),
    _CreAcctClientDupIDs_Type()
)
creAcctClientDupIDs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAcctClientDupIDs.setStatus("current")
if mibBuilder.loadTexts:
    creAcctClientDupIDs.setUnits("RADIUS packets")
if mibBuilder.loadTexts:
    creAcctClientDupIDs.setDescription("This object indicates the number of times client has received duplicate accounting responses with the same identifier. Out of these two packets, the later packet is considered as a true match.")
_CreAcctClientMalformedResponses_Type = Counter32
_CreAcctClientMalformedResponses_Object = MibScalar
creAcctClientMalformedResponses = _CreAcctClientMalformedResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 3, 12),
    _CreAcctClientMalformedResponses_Type()
)
creAcctClientMalformedResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAcctClientMalformedResponses.setStatus("current")
if mibBuilder.loadTexts:
    creAcctClientMalformedResponses.setUnits("RADIUS packets")
if mibBuilder.loadTexts:
    creAcctClientMalformedResponses.setDescription("This object indicates the number of malformed RADIUS accounting responses received. Malformed packets include packets with an invalid length.")
_CreAcctClientLastUsedSourceId_Type = RadiusSourceIdentifier
_CreAcctClientLastUsedSourceId_Object = MibScalar
creAcctClientLastUsedSourceId = _CreAcctClientLastUsedSourceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 3, 13),
    _CreAcctClientLastUsedSourceId_Type()
)
creAcctClientLastUsedSourceId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    creAcctClientLastUsedSourceId.setStatus("current")
if mibBuilder.loadTexts:
    creAcctClientLastUsedSourceId.setDescription("This MIB object indicates the last source identifier that was used to send out a RADIUS accounting request when 'extended RADIUS source ports' is configured. The source identifier is a counter that is incremented everytime a RADIUS accounting request is sent.")
_CreClientDynAuth_ObjectIdentity = ObjectIdentity
creClientDynAuth = _CreClientDynAuth_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 4)
)
_CreServerGlobal_ObjectIdentity = ObjectIdentity
creServerGlobal = _CreServerGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 5)
)
_CreServerAuthentication_ObjectIdentity = ObjectIdentity
creServerAuthentication = _CreServerAuthentication_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 6)
)
_CreServerAccounting_ObjectIdentity = ObjectIdentity
creServerAccounting = _CreServerAccounting_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 7)
)
_CreServerDynAuth_ObjectIdentity = ObjectIdentity
creServerDynAuth = _CreServerDynAuth_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 1, 8)
)
_CRadiusExtMIBConformance_ObjectIdentity = ObjectIdentity
cRadiusExtMIBConformance = _CRadiusExtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 2)
)
_CreMIBCompliances_ObjectIdentity = ObjectIdentity
creMIBCompliances = _CreMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 2, 1)
)
_CreMIBGroups_ObjectIdentity = ObjectIdentity
creMIBGroups = _CreMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 2, 2)
)

# Managed Objects groups

creClientGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 2, 2, 1)
)
creClientGlobalGroup.setObjects(
      *(("CISCO-RADIUS-EXT-MIB", "creClientTotalMaxInQLength"),
        ("CISCO-RADIUS-EXT-MIB", "creClientTotalMaxWaitQLength"),
        ("CISCO-RADIUS-EXT-MIB", "creClientTotalMaxDoneQLength"),
        ("CISCO-RADIUS-EXT-MIB", "creClientTotalAccessRejects"),
        ("CISCO-RADIUS-EXT-MIB", "creClientSourcePortRangeStart"),
        ("CISCO-RADIUS-EXT-MIB", "creClientSourcePortRangeEnd"),
        ("CISCO-RADIUS-EXT-MIB", "creClientLastUsedSourcePort"),
        ("CISCO-RADIUS-EXT-MIB", "creClientLastUsedSourceId"),
        ("CISCO-RADIUS-EXT-MIB", "creClientTotalAverageResponseDelay"),
        ("CISCO-RADIUS-EXT-MIB", "creClientTotalAccessAccepts"))
)
if mibBuilder.loadTexts:
    creClientGlobalGroup.setStatus("current")
if mibBuilder.loadTexts:
    creClientGlobalGroup.setDescription("Objects for providing aggregated statistics of RADIUS client.")

creClientAuthenenticationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 2, 2, 2)
)
creClientAuthenenticationGroup.setObjects(
      *(("CISCO-RADIUS-EXT-MIB", "creAuthClientTotalResponses"),
        ("CISCO-RADIUS-EXT-MIB", "creAuthClientTotalPacketsWithResponses"),
        ("CISCO-RADIUS-EXT-MIB", "creAuthClientTotalPacketsWithoutResponses"),
        ("CISCO-RADIUS-EXT-MIB", "creAuthClientAverageResponseDelay"),
        ("CISCO-RADIUS-EXT-MIB", "creAuthClientMaxResponseDelay"),
        ("CISCO-RADIUS-EXT-MIB", "creAuthClientTimeouts"),
        ("CISCO-RADIUS-EXT-MIB", "creAuthClientDupIDs"),
        ("CISCO-RADIUS-EXT-MIB", "creAuthClientBufferAllocFailures"),
        ("CISCO-RADIUS-EXT-MIB", "creAuthClientMaxBufferSize"),
        ("CISCO-RADIUS-EXT-MIB", "creAuthClientMalformedResponses"),
        ("CISCO-RADIUS-EXT-MIB", "creAuthClientBadAuthenticators"),
        ("CISCO-RADIUS-EXT-MIB", "creAuthClientUnknownResponses"),
        ("CISCO-RADIUS-EXT-MIB", "creAuthClientLastUsedSourceId"))
)
if mibBuilder.loadTexts:
    creClientAuthenenticationGroup.setStatus("current")
if mibBuilder.loadTexts:
    creClientAuthenenticationGroup.setDescription("Objects for providing statistics of RADIUS client authentication packets.")

creClientAccountingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 2, 2, 3)
)
creClientAccountingGroup.setObjects(
      *(("CISCO-RADIUS-EXT-MIB", "creAcctClientTotalResponses"),
        ("CISCO-RADIUS-EXT-MIB", "creAcctClientTotalPacketsWithResponses"),
        ("CISCO-RADIUS-EXT-MIB", "creAcctClientTotalPacketsWithoutResponses"),
        ("CISCO-RADIUS-EXT-MIB", "creAcctClientAverageResponseDelay"),
        ("CISCO-RADIUS-EXT-MIB", "creAcctClientMaxResponseDelay"),
        ("CISCO-RADIUS-EXT-MIB", "creAcctClientTimeouts"),
        ("CISCO-RADIUS-EXT-MIB", "creAcctClientBadAuthenticators"),
        ("CISCO-RADIUS-EXT-MIB", "creAcctClientUnknownResponses"),
        ("CISCO-RADIUS-EXT-MIB", "creAcctClientLastUsedSourceId"),
        ("CISCO-RADIUS-EXT-MIB", "creAcctClientDupIDs"),
        ("CISCO-RADIUS-EXT-MIB", "creAcctClientBufferAllocFailures"),
        ("CISCO-RADIUS-EXT-MIB", "creAcctClientMaxBufferSize"),
        ("CISCO-RADIUS-EXT-MIB", "creAcctClientMalformedResponses"))
)
if mibBuilder.loadTexts:
    creClientAccountingGroup.setStatus("current")
if mibBuilder.loadTexts:
    creClientAccountingGroup.setDescription("Objects for providing statistics of RADIUS client accounting packets.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

creMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 736, 2, 1, 1)
)
creMIBCompliance.setObjects(
      *(("CISCO-RADIUS-EXT-MIB", "creClientAuthenenticationGroup"),
        ("CISCO-RADIUS-EXT-MIB", "creClientGlobalGroup"),
        ("CISCO-RADIUS-EXT-MIB", "creClientAccountingGroup"))
)
if mibBuilder.loadTexts:
    creMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    creMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO RADIUS Extention MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-RADIUS-EXT-MIB",
    **{"RadiusSourceIdentifier": RadiusSourceIdentifier,
       "ciscoRadiusExtMIB": ciscoRadiusExtMIB,
       "cRadiusExtMIBObjects": cRadiusExtMIBObjects,
       "creClientGlobal": creClientGlobal,
       "creClientTotalMaxInQLength": creClientTotalMaxInQLength,
       "creClientTotalMaxWaitQLength": creClientTotalMaxWaitQLength,
       "creClientTotalMaxDoneQLength": creClientTotalMaxDoneQLength,
       "creClientTotalAccessRejects": creClientTotalAccessRejects,
       "creClientTotalAverageResponseDelay": creClientTotalAverageResponseDelay,
       "creClientSourcePortRangeStart": creClientSourcePortRangeStart,
       "creClientSourcePortRangeEnd": creClientSourcePortRangeEnd,
       "creClientLastUsedSourcePort": creClientLastUsedSourcePort,
       "creClientLastUsedSourceId": creClientLastUsedSourceId,
       "creClientTotalAccessAccepts": creClientTotalAccessAccepts,
       "creClientAuthentication": creClientAuthentication,
       "creAuthClientBadAuthenticators": creAuthClientBadAuthenticators,
       "creAuthClientUnknownResponses": creAuthClientUnknownResponses,
       "creAuthClientTotalPacketsWithResponses": creAuthClientTotalPacketsWithResponses,
       "creAuthClientBufferAllocFailures": creAuthClientBufferAllocFailures,
       "creAuthClientTotalResponses": creAuthClientTotalResponses,
       "creAuthClientTotalPacketsWithoutResponses": creAuthClientTotalPacketsWithoutResponses,
       "creAuthClientAverageResponseDelay": creAuthClientAverageResponseDelay,
       "creAuthClientMaxResponseDelay": creAuthClientMaxResponseDelay,
       "creAuthClientMaxBufferSize": creAuthClientMaxBufferSize,
       "creAuthClientTimeouts": creAuthClientTimeouts,
       "creAuthClientDupIDs": creAuthClientDupIDs,
       "creAuthClientMalformedResponses": creAuthClientMalformedResponses,
       "creAuthClientLastUsedSourceId": creAuthClientLastUsedSourceId,
       "creClientAccounting": creClientAccounting,
       "creAcctClientBadAuthenticators": creAcctClientBadAuthenticators,
       "creAcctClientUnknownResponses": creAcctClientUnknownResponses,
       "creAcctClientTotalPacketsWithResponses": creAcctClientTotalPacketsWithResponses,
       "creAcctClientBufferAllocFailures": creAcctClientBufferAllocFailures,
       "creAcctClientTotalResponses": creAcctClientTotalResponses,
       "creAcctClientTotalPacketsWithoutResponses": creAcctClientTotalPacketsWithoutResponses,
       "creAcctClientAverageResponseDelay": creAcctClientAverageResponseDelay,
       "creAcctClientMaxResponseDelay": creAcctClientMaxResponseDelay,
       "creAcctClientMaxBufferSize": creAcctClientMaxBufferSize,
       "creAcctClientTimeouts": creAcctClientTimeouts,
       "creAcctClientDupIDs": creAcctClientDupIDs,
       "creAcctClientMalformedResponses": creAcctClientMalformedResponses,
       "creAcctClientLastUsedSourceId": creAcctClientLastUsedSourceId,
       "creClientDynAuth": creClientDynAuth,
       "creServerGlobal": creServerGlobal,
       "creServerAuthentication": creServerAuthentication,
       "creServerAccounting": creServerAccounting,
       "creServerDynAuth": creServerDynAuth,
       "cRadiusExtMIBConformance": cRadiusExtMIBConformance,
       "creMIBCompliances": creMIBCompliances,
       "creMIBCompliance": creMIBCompliance,
       "creMIBGroups": creMIBGroups,
       "creClientGlobalGroup": creClientGlobalGroup,
       "creClientAuthenenticationGroup": creClientAuthenenticationGroup,
       "creClientAccountingGroup": creClientAccountingGroup}
)
